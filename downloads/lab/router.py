"""Educational routing lab. Offline by default; opt-in live adapters.
Do not use for private/production data without hardening and policy review.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import json
import os
import sys
from time import monotonic
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler


class RouteError(Exception):
    def __init__(self, code: str, retryable: bool = False):
        super().__init__(code)
        self.code = code
        self.retryable = retryable


@dataclass(frozen=True)
class Route:
    name: str
    local: bool
    call: Callable[[str], str]


def choose_routes(task: str, privacy: str, local: Route | None, cloud: Route | None) -> list[Route]:
    if task not in {"simple", "code", "complex"} or privacy not in {"private", "public"}:
        raise ValueError("invalid task or privacy")
    if local is not None and not local.local:
        raise ValueError("local route must be marked local")
    if cloud is not None and cloud.local:
        raise ValueError("cloud route must be marked remote")
    if privacy == "private":
        return [local] if local else []
    order = [local, cloud] if task == "simple" else [cloud, local]
    return [route for route in order if route is not None]


def execute(routes: list[Route], prompt: str, privacy: str) -> dict:
    """At most one attempt per provider. No paid or unsafe fallback."""
    if privacy not in {"private", "public"}:
        raise ValueError("invalid privacy")
    if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > 8000:
        raise RouteError("invalid_input")
    trace = []
    for route in routes:
        if privacy == "private" and not route.local:
            # Defense in depth: do not rely on the caller's routing list.
            continue
        start = monotonic()
        try:
            text = route.call(prompt)
            if not isinstance(text, str) or not text.strip():
                raise RouteError("empty_output", True)
            trace.append({"route": route.name, "status": "ok", "ms": round(1000*(monotonic()-start))})
            return {"status": "ok", "route": route.name, "answer": text, "trace": trace}
        except RouteError as exc:
            trace.append({"route": route.name, "status": exc.code, "ms": round(1000*(monotonic()-start))})
            if not exc.retryable:
                return {"status": "blocked", "reason": exc.code, "trace": trace}
    return {"status": "unavailable", "reason": "no_eligible_successful_route", "trace": trace}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RouteError("unexpected_redirect")


def http_json(url: str, payload: dict | None, headers: dict, *, local: bool = False) -> dict:
    """Bounded HTTP response, no redirects; disable environment proxies locally."""
    opener = build_opener(NoRedirect(), ProxyHandler({})) if local else build_opener(NoRedirect())
    req = Request(url, data=json.dumps(payload).encode() if payload is not None else None,
                  headers={"Content-Type": "application/json", **headers})
    try:
        with opener.open(req, timeout=30) as resp:
            raw = resp.read(2_000_001)
            if len(raw) > 2_000_000:
                raise RouteError("response_too_large")
            result = json.loads(raw)
            if not isinstance(result, dict):
                raise RouteError("invalid_response", True)
            return result
    except HTTPError as exc:
        # No same-provider retry: a 429 is not a license to exceed quota.
        retryable = exc.code in {408, 429, 500, 502, 503, 504}
        raise RouteError(f"http_{exc.code}", retryable) from None
    except (URLError, TimeoutError):
        raise RouteError("network_or_timeout", True) from None
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise RouteError("invalid_response", True) from None


def local_adapter(model: str = "qwen3:4b") -> Route:
    # Fixed loopback endpoint. Use a downloaded model, not an Ollama cloud tag.
    if model.endswith(":cloud") or model.startswith("cloud/"):
        raise RouteError("cloud_model_not_allowed_locally")

    def call(prompt: str) -> str:
        response = http_json("http://127.0.0.1:11434/api/chat", {
            "model": model, "messages": [{"role": "user", "content": prompt}],
            "stream": False, "options": {"num_ctx": 4096, "num_predict": 256},
        }, {}, local=True)
        message = response.get("message")
        if not isinstance(message, dict) or response.get("error"):
            raise RouteError("invalid_local_response", True)
        return message.get("content", "")
    return Route("ollama-local", True, call)


def is_free_entry(entry: dict, model: str) -> bool:
    """Require the exact explicitly free ID and zero advertised prompt/completion rates."""
    if model != "openrouter/free" and not model.endswith(":free"):
        return False
    if not isinstance(entry, dict) or entry.get("id") != model:
        return False
    rates = entry.get("pricing")
    if not isinstance(rates, dict):
        return False
    try:
        if not {"prompt", "completion"}.issubset(rates):
            return False
        # Fail closed on any non-zero/unknown advertised rate.
        return all(Decimal(str(value)) == 0 for value in rates.values())
    except (InvalidOperation, ValueError, TypeError):
        return False


def openrouter_adapter(model: str = "openrouter/free") -> Route:
    """Optional public-data adapter. Checks current catalog before each inference."""
    if model != "openrouter/free" and not model.endswith(":free"):
        raise RouteError("not_an_explicit_free_model")
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RouteError("missing_openrouter_api_key")
    headers = {"Authorization": f"Bearer {key}"}

    def call(prompt: str) -> str:
        catalog = http_json("https://openrouter.ai/api/v1/models", None, headers)
        entries = catalog.get("data", [])
        if not isinstance(entries, list) or not any(is_free_entry(e, model) for e in entries):
            raise RouteError("free_price_not_verified")
        response = http_json("https://openrouter.ai/api/v1/chat/completions", {
            "model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 256, "stream": False,
            # No paid tools, extra model list or plugins.
        }, headers)
        if response.get("error"):
            raise RouteError("provider_error")
        choices = response.get("choices")
        if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
            raise RouteError("invalid_cloud_response", True)
        choice = choices[0]
        if choice.get("finish_reason") == "content_filter":
            raise RouteError("policy_refusal")
        message = choice.get("message", {})
        if not isinstance(message, dict) or message.get("refusal"):
            raise RouteError("policy_refusal")
        return message.get("content", "")
    return Route("openrouter-free", False, call)


def simulated(name: str, local: bool, fail: bool = False) -> Route:
    def call(prompt: str) -> str:
        if fail:
            raise RouteError("simulated_429", True)
        return f"[SIMULADO: {name}] Respuesta de prueba; no se ha ejecutado un modelo."
    return Route(name, local, call)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=["simple", "code", "complex"], default="simple")
    parser.add_argument("--privacy", choices=["private", "public"], default="private")
    parser.add_argument("--prompt", default="Clasifica el ticket de ejemplo: la API devuelve 503.")
    parser.add_argument("--simulate-failure", action="store_true", help="Simular fallo transitorio del primer proveedor")
    parser.add_argument("--no-local", action="store_true")
    parser.add_argument("--no-cloud", action="store_true")
    parser.add_argument("--live-local", action="store_true", help="Usar Ollama local, no una simulacion")
    parser.add_argument("--live-cloud", action="store_true", help="Enviar SOLO datos publicos/sinteticos a OpenRouter")
    parser.add_argument("--local-model", default="qwen3:4b")
    parser.add_argument("--free-model", default="openrouter/free")
    args = parser.parse_args()
    if args.live_cloud and args.privacy != "public":
        parser.error("--live-cloud requiere --privacy public y datos publicos/sinteticos")
    if args.simulate_failure and (args.live_cloud or args.live_local):
        parser.error("--simulate-failure solo se admite en modo simulado")
    try:
        if args.live_cloud or args.live_local:
            local = local_adapter(args.local_model) if args.live_local and not args.no_local else None
            cloud = openrouter_adapter(args.free_model) if args.live_cloud and not args.no_cloud else None
        else:
            local = None if args.no_local else simulated("local", True)
            cloud = None if args.no_cloud else simulated("free-cloud", False)
        routes = choose_routes(args.task, args.privacy, local, cloud)
        if args.simulate_failure and routes:
            routes[0] = simulated(routes[0].name, routes[0].local, True)
        output = execute(routes, args.prompt, args.privacy)
    except RouteError as exc:
        output = {"status": "blocked", "reason": exc.code, "trace": []}
    print(json.dumps(output, ensure_ascii=True, indent=2))
    return 0 if output["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
