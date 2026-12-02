import os
import unittest
from unittest.mock import patch
from router import Route, RouteError, choose_routes, execute, simulated, is_free_entry, openrouter_adapter, local_adapter


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.local = simulated("local", True)
        self.cloud = simulated("cloud", False)

    def test_simple_prefers_local(self):
        self.assertEqual([r.name for r in choose_routes("simple", "public", self.local, self.cloud)], ["local", "cloud"])

    def test_complex_prefers_cloud(self):
        self.assertEqual([r.name for r in choose_routes("complex", "public", self.local, self.cloud)], ["cloud", "local"])

    def test_private_cloud_never_called(self):
        called = []
        cloud = Route("cloud", False, lambda p: called.append(p) or "bad")
        result = execute([cloud], "private", "private")
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(called, [])

    def test_private_without_local(self):
        self.assertEqual(choose_routes("complex", "private", None, self.cloud), [])

    def test_transient_fallback(self):
        result = execute([simulated("cloud", False, True), self.local], "synthetic", "public")
        self.assertEqual(result["route"], "local")
        self.assertEqual(result["trace"][0]["status"], "simulated_429")

    def test_non_retryable_failure_stops(self):
        def fail(_):
            raise RouteError("http_403")
        result = execute([Route("cloud", False, fail), self.local], "synthetic", "public")
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(len(result["trace"]), 1)

    def test_empty_output_fallback(self):
        result = execute([Route("local", True, lambda _: ""), self.cloud], "synthetic", "public")
        self.assertEqual(result["route"], "cloud")

    def test_catalog_fail_closed(self):
        model = "example/model:free"
        self.assertTrue(is_free_entry({"id":model,"pricing":{"prompt":"0","completion":"0"}}, model))
        self.assertFalse(is_free_entry({"id":model,"pricing":{"prompt":"0","completion":"0.1"}}, model))
        self.assertFalse(is_free_entry({"id":model,"pricing":{"prompt":"0"}}, model))
        self.assertFalse(is_free_entry({"id":"paid","pricing":{"prompt":"0","completion":"0"}}, "paid"))

    @patch.dict(os.environ, {"OPENROUTER_API_KEY":"test-key"})
    @patch("router.http_json")
    def test_cloud_catalog_blocks_unverified_price(self, http):
        http.return_value = {"data": []}
        result = execute([openrouter_adapter()], "synthetic", "public")
        self.assertEqual(result["reason"], "free_price_not_verified")
        self.assertEqual(http.call_count, 1)

    @patch.dict(os.environ, {"OPENROUTER_API_KEY":"test-key"})
    @patch("router.http_json")
    def test_cloud_mock_success(self, http):
        http.side_effect = [{"data":[{"id":"openrouter/free","pricing":{"prompt":"0","completion":"0"}}]}, {"choices":[{"message":{"content":"example"}}]}]
        result = execute([openrouter_adapter()], "synthetic", "public")
        self.assertEqual(result["answer"], "example")
        self.assertEqual(http.call_count, 2)

    @patch("router.http_json")
    def test_local_mock_success(self, http):
        http.return_value = {"message":{"content":"example"}}
        result = execute([local_adapter()], "private", "private")
        self.assertEqual(result["answer"], "example")
        self.assertTrue(http.call_args.kwargs["local"])

    def test_local_cloud_tag_rejected(self):
        with self.assertRaises(RouteError):
            local_adapter("model:cloud")

    def test_invalid_prompt(self):
        with self.assertRaises(RouteError):
            execute([self.local], "", "public")


if __name__ == "__main__":
    unittest.main()
