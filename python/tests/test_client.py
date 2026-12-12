"""Tests for the Python client.

Offline tests use a tiny local HTTP server that records what the client sends.
Live tests run only when SOCIALBATCH_TEST_URL and SOCIALBATCH_TEST_KEY are set (use a test account);
they call free endpoints only (pricing, quote, account) plus an invalid-key check, spending 0 credits.

    python -m unittest discover -s tests -v
"""
from __future__ import annotations

import json
import os
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from socialbatchapi import PLATFORMS, SocialBatchAPI, SocialBatchAPIError, __version__  # noqa: E402

EXPECTED_16_PLATFORMS = (
    "tiktok",
    "instagram",
    "youtube",
    "threads",
    "facebook",
    "x",
    "reddit",
    "linkedin",
    "douyin",
    "xiaohongshu",
    "bilibili",
    "weibo",
    "wechat_channels",
    "wechat_mp",
    "kuaishou",
    "zhihu",
)


class _Recorder(BaseHTTPRequestHandler):
    seen: list = []
    reply: tuple = (200, "application/json", b"{}")
    replies: list = []

    def _handle(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b""
        type(self).seen.append(
            {
                "method": self.command,
                "path": self.path,
                "headers": dict(self.headers),
                "body": json.loads(body) if body else None,
            }
        )
        if type(self).replies:
            status, ctype, raw = type(self).replies.pop(0)
        else:
            status, ctype, raw = type(self).reply
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    do_GET = do_POST = _handle

    def log_message(self, *a):
        pass


class OfflineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), _Recorder)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.srv.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        _Recorder.seen = []
        _Recorder.replies = []
        _Recorder.reply = (200, "application/json", b'{"ok": true}')

    def test_version_and_16_platforms(self):
        self.assertEqual(__version__, "0.2.1")
        self.assertEqual(len(PLATFORMS), 16)
        self.assertEqual(PLATFORMS, EXPECTED_16_PLATFORMS)
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        sb.account()
        self.assertEqual(_Recorder.seen[0]["headers"]["User-Agent"], "socialbatchapi-python/0.2.1")

    def test_posts_sends_body_key_and_idempotency(self):
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        self.assertEqual(
            sb.posts(
                ["https://x.com/a/status/1"],
                include_transcript=True,
                fields=["id"],
                idempotency_key="k1",
            ),
            {"ok": True},
        )
        r = _Recorder.seen[0]
        self.assertEqual((r["method"], r["path"]), ("POST", "/v1/posts"))
        self.assertEqual(r["headers"]["Authorization"], "Bearer sb_live_test")
        self.assertEqual(r["headers"]["Idempotency-Key"], "k1")
        self.assertEqual(
            r["body"],
            {
                "urls": ["https://x.com/a/status/1"],
                "include_transcript": True,
                "format": "json",
                "fields": ["id"],
            },
        )

    def test_profiles_comments_search_batches_across_16_platforms(self):
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        sb.profiles(["tiktok:@creator", "threads:@meta", "zhihu:creator"], limit=20)
        sb.comments(["https://youtu.be/x"], limit=20, sort="latest")
        sb.search(
            [
                {"platform": "youtube", "query": "mcp"},
                {"platform": "reddit", "query": "ai agents"},
                {"platform": "linkedin", "query": "b2b workflow"},
                {"platform": "kuaishou", "query": "short video"},
                {"platform": "zhihu", "query": "llm"},
            ],
            limit=20,
        )
        sb.create_batch("post", urls=["https://www.xiaohongshu.com/explore/66a1b2c3"], webhook_url="https://example.com/hook")
        bodies = [(r["path"], r["body"]) for r in _Recorder.seen]
        self.assertEqual(
            bodies[0],
            (
                "/v1/profiles",
                {
                    "targets": ["tiktok:@creator", "threads:@meta", "zhihu:creator"],
                    "include_posts": True,
                    "format": "json",
                    "limit": 20,
                },
            ),
        )
        self.assertEqual(
            bodies[1],
            ("/v1/comments", {"urls": ["https://youtu.be/x"], "format": "json", "limit": 20, "sort": "latest"}),
        )
        self.assertEqual(
            bodies[2],
            (
                "/v1/search",
                {
                    "queries": [
                        {"platform": "youtube", "query": "mcp"},
                        {"platform": "reddit", "query": "ai agents"},
                        {"platform": "linkedin", "query": "b2b workflow"},
                        {"platform": "kuaishou", "query": "short video"},
                        {"platform": "zhihu", "query": "llm"},
                    ],
                    "format": "json",
                    "limit": 20,
                },
            ),
        )
        self.assertEqual(
            bodies[3],
            (
                "/v1/batches",
                {
                    "action": "post",
                    "urls": ["https://www.xiaohongshu.com/explore/66a1b2c3"],
                    "webhook_url": "https://example.com/hook",
                },
            ),
        )

    def test_charged_credits_batch_wait_and_pagination(self):
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        _Recorder.replies = [
            (
                200,
                "application/json",
                json.dumps(
                    {
                        "batch": {
                            "id": "bat_10k",
                            "action": "post",
                            "status": "processing",
                            "total": 2,
                            "completed": 1,
                            "failed": 0,
                            "queued": 0,
                            "processing": 1,
                            "charged_credits": 3,
                            "charged_usd": 0.0003,
                        },
                        "items": [],
                    }
                ).encode("utf-8"),
            ),
            (
                200,
                "application/json",
                json.dumps(
                    {
                        "batch": {
                            "id": "bat_10k",
                            "action": "post",
                            "status": "completed",
                            "total": 2,
                            "completed": 1,
                            "failed": 1,
                            "queued": 0,
                            "processing": 0,
                            "charged_credits": 3,
                            "charged_usd": 0.0003,
                        },
                        "items": [],
                    }
                ).encode("utf-8"),
            ),
            (
                200,
                "application/json",
                json.dumps(
                    {
                        "batch": {"id": "bat_10k", "status": "completed", "charged_credits": 3},
                        "items": [
                            {"id": "job_1", "platform": "x", "status": "completed", "charged_credits": 3},
                            {"id": "job_2", "platform": "tiktok", "status": "failed", "charged_credits": 0},
                        ],
                    }
                ).encode("utf-8"),
            ),
        ]
        summary = sb.wait_for_batch("bat_10k", poll_seconds=0.01, timeout=2.0)
        self.assertEqual(summary["status"], "completed")
        self.assertEqual(summary["charged_credits"], 3)
        items = list(sb.iter_batch_items("bat_10k", page_size=10))
        self.assertEqual([i["charged_credits"] for i in items], [3, 0])

    def test_pricing_quote_and_account_10k_credit_fields(self):
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        _Recorder.replies = [
            (
                200,
                "application/json",
                json.dumps(
                    {
                        "currency": "credits",
                        "credits_per_usd": 10000,
                        "credit_usd": 0.0001,
                        "signup_bonus_credits": 2000,
                        "platforms": [{"platform": p} for p in EXPECTED_16_PLATFORMS],
                    }
                ).encode("utf-8"),
            ),
            (
                200,
                "application/json",
                json.dumps({"estimated_total_credits": 13, "reserved_total_credits": 13}).encode("utf-8"),
            ),
            (
                200,
                "application/json",
                json.dumps({"balance_credits": 2000, "reserved_credits": 0, "available_credits": 2000}).encode(
                    "utf-8"
                ),
            ),
        ]
        p = sb.pricing()
        self.assertEqual(p["currency"], "credits")
        self.assertEqual(p["credits_per_usd"], 10000)
        self.assertEqual(len(p["platforms"]), 16)
        q = sb.quote("post", urls=["https://x.com/a/status/1", "https://www.tiktok.com/@a/video/1"])
        self.assertEqual(q["estimated_total_credits"], 13)
        a = sb.account()
        self.assertEqual(a["available_credits"], 2000)

    def test_get_batch_query_and_text_format(self):
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        _Recorder.reply = (200, "text/markdown; charset=utf-8", b"# results")
        self.assertEqual(
            sb.get_batch("bat_1", format="markdown", fields=["id", "stats"], limit=50, offset=50),
            "# results",
        )
        self.assertEqual(_Recorder.seen[0]["path"], "/v1/batches/bat_1?format=markdown&limit=50&offset=50&fields=id%2Cstats")

    def test_free_endpoints_send_no_key(self):
        sb = SocialBatchAPI("", base_url=self.base)
        sb.pricing()
        sb.quote("post", urls=["https://youtu.be/x"])
        self.assertTrue(all("Authorization" not in r["headers"] for r in _Recorder.seen))

    def test_missing_key_fails_before_any_request(self):
        sb = SocialBatchAPI("", base_url=self.base)
        with self.assertRaises(SocialBatchAPIError) as cm:
            sb.posts(["https://youtu.be/x"])
        self.assertEqual(cm.exception.code, "missing_api_key")
        self.assertEqual(_Recorder.seen, [])

    def test_error_body_is_parsed(self):
        _Recorder.reply = (
            402,
            "application/json",
            b'{"detail":{"error":{"code":"insufficient_balance","message":"Top up first."}}}',
        )
        sb = SocialBatchAPI("sb_live_test", base_url=self.base)
        with self.assertRaises(SocialBatchAPIError) as cm:
            sb.account()
        e = cm.exception
        self.assertEqual((e.status, e.code, e.message), (402, "insufficient_balance", "Top up first."))

    def test_env_key(self):
        os.environ["SOCIALBATCH_API_KEY"] = " sb_live_env "
        try:
            self.assertEqual(SocialBatchAPI().api_key, "sb_live_env")
        finally:
            del os.environ["SOCIALBATCH_API_KEY"]


@unittest.skipUnless(
    os.environ.get("SOCIALBATCH_TEST_URL") and os.environ.get("SOCIALBATCH_TEST_KEY"),
    "set SOCIALBATCH_TEST_URL and SOCIALBATCH_TEST_KEY to run live tests",
)
class LiveTests(unittest.TestCase):
    def setUp(self):
        self.sb = SocialBatchAPI(os.environ["SOCIALBATCH_TEST_KEY"], base_url=os.environ["SOCIALBATCH_TEST_URL"])

    def test_pricing_quote_account(self):
        p = self.sb.pricing()
        self.assertEqual(p["currency"], "credits")
        self.assertEqual(p["credits_per_usd"], 10000)
        self.assertEqual(len(p["platforms"]), 16)
        q = self.sb.quote("post", urls=["https://www.tiktok.com/@creator/video/742891034819201"])
        self.assertIn("estimated_total_credits", q)
        a = self.sb.account()
        self.assertIn("balance_credits", a)

    def test_bad_key_is_401(self):
        bad = SocialBatchAPI("sb_live_" + "0" * 40, base_url=os.environ["SOCIALBATCH_TEST_URL"])
        with self.assertRaises(SocialBatchAPIError) as cm:
            bad.account()
        self.assertEqual((cm.exception.status, cm.exception.code), (401, "invalid_api_key"))


if __name__ == "__main__":
    unittest.main()
