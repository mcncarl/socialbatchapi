"""A small, dependency-free client for the SocialBatchAPI REST API.

Covers all 16 supported social media platforms (8 global: tiktok, instagram, youtube,
threads, facebook, x, reddit, linkedin; 8 Chinese: douyin, xiaohongshu, bilibili, weibo,
wechat_channels, wechat_mp, kuaishou, zhihu) with prepaid credit billing ($1 = 10,000
credits, 1 credit = $0.0001).

Every method returns the parsed JSON body (a dict), or text for the markdown / jsonl / csv
formats. JSON batch and item payloads report both `charged_credits` (integer credits) and
`charged_usd`. Errors raise SocialBatchAPIError with the HTTP status, the error code, and
the message returned by the API. Nothing here retries a paid request on its own: pass an
`idempotency_key` if you want to retry safely after a timeout.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Iterator, Literal, Mapping, Optional, Sequence, Tuple, Union

DEFAULT_BASE_URL = "https://socialbatchapi.com"
_USER_AGENT = "socialbatchapi-python/0.2.4"
_TEXT_FORMATS = ("markdown", "jsonl", "csv")
_DONE = ("completed", "failed", "cancelled")

Platform = Literal[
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
]

PLATFORMS: Tuple[Platform, ...] = (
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

Action = Literal["post", "profile", "comments", "search", "xingtu", "pugongying"]
Format = Literal["json", "markdown", "markdown_full", "jsonl", "csv", "csv_items"]
Query = Union[str, Mapping[str, Any]]


class SocialBatchAPIError(Exception):
    """The API answered with an error status.

    status:  HTTP status code (401, 402, 409, 429, ...)
    code:    machine-readable code such as "missing_api_key", "insufficient_balance", "rate_limited"
    message: human-readable message from the API
    body:    the full parsed error body (or raw text)
    """

    def __init__(self, status: int, code: str, message: str, body: Any = None):
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.body = body


class SocialBatchAPI:
    """Client for https://socialbatchapi.com across 16 global and Chinese social platforms.

    Billing uses prepaid credits ($1 = 10,000 credits, 1 credit = $0.0001). Batch responses
    include `batch["charged_credits"]` and per-item `charged_credits` (0 credits for failed
    items in an accepted batch). Accounts that have never topped up can send up to 20 items per
    request and 100 in any 60 minutes. The larger limits below apply after a top-up.

    api_key:  an `sb_live_...` key. Defaults to the SOCIALBATCH_API_KEY environment variable.
              Only quote() and pricing() work without a key.
    base_url: defaults to https://socialbatchapi.com
    timeout:  seconds to wait for one HTTP response (requests that wait for results can take a while).
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 120.0,
    ):
        self.api_key = (api_key if api_key is not None else os.environ.get("SOCIALBATCH_API_KEY", "")).strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    # ---------- data ----------

    def posts(
        self,
        urls: Sequence[str],
        *,
        include_transcript: bool = False,
        format: str = "json",
        fields: Optional[Sequence[str]] = None,
        wait: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> Any:
        """Fetch public post or video details (1–1,000 links, any mix of supported platforms).

        Call pricing() for current per-post rates and quote() for a batch estimate.
        Captions and provider transcripts use the platform add-on. When SocialBatchAPI
        transcribes audio, charges depend on duration. For Xiaohongshu the audio option
        also includes a one-time media retrieval fee per video.

        In `format="json"`, returns `{"batch": {..., "charged_credits": int, "charged_usd": float},
        "items": [{..., "charged_credits": int, "result": {...}}]}`.
        """
        body = {"urls": list(urls), "include_transcript": include_transcript, "format": format, **extra}
        return self._post_action("/v1/posts", body, fields, wait, idempotency_key)

    def profiles(
        self,
        targets: Sequence[str],
        *,
        include_posts: bool = True,
        limit: Optional[int] = None,
        format: str = "json",
        fields: Optional[Sequence[str]] = None,
        wait: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> Any:
        """Fetch public creator profiles, optionally with recent posts (1–100 targets).

        A target is a profile URL or `platform:handle` (e.g. `"tiktok:@creator"`, `"x:@handle"`).
        With include_posts=False each profile is billed once. With include_posts=True,
        billing is per delivered page. Page size differs by platform, see pricing(). A profile
        without posts costs at most the profile-only price.
        JSON responses report `batch["charged_credits"]` and per-item `charged_credits`.
        """
        body = {"targets": list(targets), "include_posts": include_posts, "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        return self._post_action("/v1/profiles", body, fields, wait, idempotency_key)

    def comments(
        self,
        urls: Sequence[str],
        *,
        limit: Optional[int] = None,
        sort: Optional[str] = None,
        format: str = "json",
        fields: Optional[Sequence[str]] = None,
        wait: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> Any:
        """Fetch public comments on posts (1–200 post URLs), billed per delivered page (size differs by platform).

        `sort`: `"popular"` across platforms, `"latest"` where supported, or `"most_liked"` on Xiaohongshu.
        JSON responses report `batch["charged_credits"]` and per-item `charged_credits`.
        """
        body = {"urls": list(urls), "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        if sort is not None:
            body["sort"] = sort
        return self._post_action("/v1/comments", body, fields, wait, idempotency_key)

    def search(
        self,
        queries: Sequence[Query],
        *,
        limit: Optional[int] = None,
        sort: Optional[str] = None,
        format: str = "json",
        fields: Optional[Sequence[str]] = None,
        wait: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> Any:
        """Run keyword search on public posts (1–50 queries), billed per delivered page (size differs by platform).

        `queries`: `[{"platform": "youtube", "query": "mcp server"}, ...]` across any active
        platform in `PLATFORMS` (`xiaohongshu` accepts input alias `rednote`; check `pricing()`
        for `available` and `paused_actions`).
        JSON responses report `batch["charged_credits"]` and per-item `charged_credits`.
        """
        body = {"queries": [dict(q) if isinstance(q, Mapping) else q for q in queries], "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        if sort is not None:
            body["sort"] = sort
        return self._post_action("/v1/search", body, fields, wait, idempotency_key)

    def create_batch(
        self,
        action: str,
        *,
        urls: Optional[Sequence[str]] = None,
        targets: Optional[Sequence[str]] = None,
        queries: Optional[Sequence[Query]] = None,
        webhook_url: Optional[str] = None,
        idempotency_key: Optional[str] = None,
        **extra: Any,
    ) -> Dict[str, Any]:
        """Queue an asynchronous batch without waiting (`action`: post, profile, comments, search, xingtu or pugongying).

        For xingtu (Douyin creators) and pugongying (Xiaohongshu creators) also pass `dataset`, and `params` if needed.

        Poll with `wait_for_batch()` / `get_batch()`, or pass `webhook_url` to receive
        `batch.completed` when finished.
        """
        body: Dict[str, Any] = {"action": action, **extra}
        if urls is not None:
            body["urls"] = list(urls)
        if targets is not None:
            body["targets"] = list(targets)
        if queries is not None:
            body["queries"] = [dict(q) if isinstance(q, Mapping) else q for q in queries]
        if webhook_url:
            body["webhook_url"] = webhook_url
        return self._request("POST", "/v1/batches", body=body, idempotency_key=idempotency_key)

    def get_batch(
        self,
        batch_id: str,
        *,
        format: str = "json",
        fields: Optional[Sequence[str]] = None,
        limit: int = 100,
        offset: int = 0,
    ) -> Any:
        """Retrieve one page of a batch's status and results (`limit` 1–500).

        In `format="json"`, returns `{"batch": {..., "charged_credits": int, "charged_usd": float},
        "offset": int, "limit": int, "items": [...]}`.
        """
        params: Dict[str, Any] = {"format": format, "limit": limit, "offset": offset}
        if fields:
            params["fields"] = ",".join(fields)
        return self._request("GET", f"/v1/batches/{urllib.parse.quote(batch_id, safe='')}", params=params)

    def iter_batch_items(
        self,
        batch_id: str,
        *,
        fields: Optional[Sequence[str]] = None,
        page_size: int = 500,
    ) -> Iterator[Dict[str, Any]]:
        """Yield every item dict of a batch, page by page (each item includes `charged_credits`)."""
        offset = 0
        while True:
            page = self.get_batch(batch_id, fields=fields, limit=page_size, offset=offset)
            items = page.get("items") or []
            yield from items
            if len(items) < page_size:
                return
            offset += len(items)

    def wait_for_batch(self, batch_id: str, *, poll_seconds: float = 3.0, timeout: float = 900.0) -> Dict[str, Any]:
        """Poll until the batch finishes; returns the `batch` summary dict (including `charged_credits`)."""
        deadline = time.monotonic() + timeout
        while True:
            summary = self.get_batch(batch_id, limit=1)["batch"]
            if summary.get("status") in _DONE or (
                summary.get("queued", 0) == 0
                and summary.get("processing", 0) == 0
                and summary.get("total", 0) > 0
            ):
                return summary
            if time.monotonic() >= deadline:
                raise TimeoutError(f"batch {batch_id} still running after {timeout:.0f}s")
            time.sleep(poll_seconds)

    def job(self, job_id: str, *, fields: Optional[Sequence[str]] = None) -> Dict[str, Any]:
        """Retrieve a single job item by ID (includes `charged_credits` and `result`)."""
        params = {"fields": ",".join(fields)} if fields else None
        return self._request("GET", f"/v1/jobs/{urllib.parse.quote(job_id, safe='')}", params=params)

    # ---------- account and prices ----------

    def account(self) -> Dict[str, Any]:
        """Credit balance (`balance_credits`, `reserved_credits`, `available_credits`) and limits. Free."""
        return self._request("GET", "/v1/account")

    def pricing(self) -> Dict[str, Any]:
        """Live 16-platform credit price sheet (`$1 = 10,000 credits`, `1 credit = $0.0001`). No key needed."""
        return self._request("GET", "/v1/pricing", auth=False)

    def quote(
        self,
        action: str = "post",
        *,
        urls: Optional[Sequence[str]] = None,
        targets: Optional[Sequence[str]] = None,
        queries: Optional[Sequence[Query]] = None,
        **extra: Any,
    ) -> Dict[str, Any]:
        """Zero-cost credit estimate (`estimated_total_credits`, `reserved_total_credits`) before running a batch. No key needed."""
        body: Dict[str, Any] = {"action": action, **extra}
        if urls is not None:
            body["urls"] = list(urls)
        if targets is not None:
            body["targets"] = list(targets)
        if queries is not None:
            body["queries"] = [dict(q) if isinstance(q, Mapping) else q for q in queries]
        return self._request("POST", "/v1/quote", body=body, auth=False)

    # ---------- plumbing ----------

    def _post_action(
        self,
        path: str,
        body: Dict[str, Any],
        fields: Optional[Sequence[str]],
        wait: Optional[bool],
        idempotency_key: Optional[str],
    ) -> Any:
        if fields:
            body["fields"] = list(fields)
        if wait is not None:
            body["wait"] = wait
        return self._request(
            "POST",
            path,
            body=body,
            idempotency_key=idempotency_key,
            text=str(body.get("format", "json")).lower() in _TEXT_FORMATS,
        )

    def _request(
        self,
        method: str,
        path: str,
        *,
        body: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
        auth: bool = True,
        text: Optional[bool] = None,
    ) -> Any:
        url = self.base_url + path
        if params:
            url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        headers = {"Accept": "application/json", "User-Agent": _USER_AGENT}
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        if auth:
            if not self.api_key:
                raise SocialBatchAPIError(
                    401,
                    "missing_api_key",
                    "Set SOCIALBATCH_API_KEY or pass api_key=. Get a key at https://socialbatchapi.com/console",
                )
            headers["Authorization"] = f"Bearer {self.api_key}"
        if idempotency_key:
            headers["Idempotency-Key"] = idempotency_key
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read()
                ctype = resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            raw = e.read()
            raise _error_from(e.code, raw) from None
        if (
            text
            or (params and str(params.get("format", "json")).lower() in _TEXT_FORMATS)
            or not ctype.startswith("application/json")
        ):
            return raw.decode("utf-8", "replace")
        return json.loads(raw.decode("utf-8")) if raw else None


def _error_from(status: int, raw: bytes) -> SocialBatchAPIError:
    text = raw.decode("utf-8", "replace")
    try:
        body = json.loads(text)
    except ValueError:
        return SocialBatchAPIError(status, "http_error", text[:300] or f"HTTP {status}", text)
    err = body
    if isinstance(err, dict) and isinstance(err.get("detail"), dict):
        err = err["detail"]
    if isinstance(err, dict) and isinstance(err.get("error"), dict):
        e = err["error"]
        return SocialBatchAPIError(status, str(e.get("code") or "error"), str(e.get("message") or ""), body)
    return SocialBatchAPIError(status, "error", text[:300], body)
