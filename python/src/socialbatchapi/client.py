"""A small, dependency-free client for the SocialBatchAPI REST API.

Every method returns the parsed JSON body (a dict), or text for the markdown / jsonl / csv
formats. Errors raise SocialBatchAPIError with the HTTP status, the error code and message
the API returned. Nothing here retries a paid request on its own: pass an idempotency_key
if you want to retry safely after a timeout.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Iterator, Mapping, Optional, Sequence, Union

DEFAULT_BASE_URL = "https://socialbatchapi.com"
_USER_AGENT = "socialbatchapi-python/0.1.0"
_TEXT_FORMATS = ("markdown", "jsonl", "csv")
_DONE = ("completed", "failed", "cancelled")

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
    """Client for https://socialbatchapi.com.

    api_key:  an `sb_live_...` key. Defaults to the SOCIALBATCH_API_KEY environment variable.
              Only quote() and pricing() work without a key.
    base_url: defaults to https://socialbatchapi.com
    timeout:  seconds to wait for one HTTP response (requests that wait for results can take a while).
    """

    def __init__(self, api_key: Optional[str] = None, *, base_url: str = DEFAULT_BASE_URL, timeout: float = 120.0):
        self.api_key = (api_key if api_key is not None else os.environ.get("SOCIALBATCH_API_KEY", "")).strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    # ---------- data ----------

    def posts(self, urls: Sequence[str], *, include_transcript: bool = False, format: str = "json",
              fields: Optional[Sequence[str]] = None, wait: Optional[bool] = None,
              idempotency_key: Optional[str] = None, **extra: Any) -> Any:
        """Public post details (1–1,000 links, platforms can be mixed). From $0.005 per post.

        include_transcript=True adds what is said in each video: +$0.005 when captions exist,
        otherwise $0.005 per minute of speech-to-text.
        """
        body = {"urls": list(urls), "include_transcript": include_transcript, "format": format, **extra}
        return self._post_action("/v1/posts", body, fields, wait, idempotency_key)

    def profiles(self, targets: Sequence[str], *, include_posts: bool = True, limit: Optional[int] = None,
                 format: str = "json", fields: Optional[Sequence[str]] = None, wait: Optional[bool] = None,
                 idempotency_key: Optional[str] = None, **extra: Any) -> Any:
        """Public creator profiles, optionally with recent posts (1–100 targets).

        A target is a profile URL or `platform:handle`, e.g. "tiktok:@creator".
        """
        body = {"targets": list(targets), "include_posts": include_posts, "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        return self._post_action("/v1/profiles", body, fields, wait, idempotency_key)

    def comments(self, urls: Sequence[str], *, limit: Optional[int] = None, sort: Optional[str] = None,
                 format: str = "json", fields: Optional[Sequence[str]] = None, wait: Optional[bool] = None,
                 idempotency_key: Optional[str] = None, **extra: Any) -> Any:
        """Public comments on posts. sort: "popular" everywhere, "latest" where the platform offers it."""
        body = {"urls": list(urls), "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        if sort is not None:
            body["sort"] = sort
        return self._post_action("/v1/comments", body, fields, wait, idempotency_key)

    def search(self, queries: Sequence[Query], *, limit: Optional[int] = None, sort: Optional[str] = None,
               format: str = "json", fields: Optional[Sequence[str]] = None, wait: Optional[bool] = None,
               idempotency_key: Optional[str] = None, **extra: Any) -> Any:
        """Keyword search on public posts.

        queries: [{"platform": "youtube", "query": "mcp server"}, ...]
        """
        body = {"queries": [dict(q) if isinstance(q, Mapping) else q for q in queries], "format": format, **extra}
        if limit is not None:
            body["limit"] = limit
        if sort is not None:
            body["sort"] = sort
        return self._post_action("/v1/search", body, fields, wait, idempotency_key)

    def create_batch(self, action: str, *, urls: Optional[Sequence[str]] = None,
                     targets: Optional[Sequence[str]] = None, queries: Optional[Sequence[Query]] = None,
                     webhook_url: Optional[str] = None, idempotency_key: Optional[str] = None, **extra: Any) -> Any:
        """Queue a batch without waiting (action: post, profile, comments or search).

        Poll it with wait_for_batch() / get_batch(), or pass webhook_url to be called when it finishes.
        """
        body: dict = {"action": action, **extra}
        if urls is not None:
            body["urls"] = list(urls)
        if targets is not None:
            body["targets"] = list(targets)
        if queries is not None:
            body["queries"] = [dict(q) if isinstance(q, Mapping) else q for q in queries]
        if webhook_url:
            body["webhook_url"] = webhook_url
        return self._request("POST", "/v1/batches", body=body, idempotency_key=idempotency_key)

    def get_batch(self, batch_id: str, *, format: str = "json", fields: Optional[Sequence[str]] = None,
                  limit: int = 100, offset: int = 0) -> Any:
        """One page of a batch's results (limit 1–500)."""
        params: dict = {"format": format, "limit": limit, "offset": offset}
        if fields:
            params["fields"] = ",".join(fields)
        return self._request("GET", f"/v1/batches/{urllib.parse.quote(batch_id, safe='')}", params=params)

    def iter_batch_items(self, batch_id: str, *, fields: Optional[Sequence[str]] = None,
                         page_size: int = 500) -> Iterator[dict]:
        """Every item of a batch, page by page."""
        offset = 0
        while True:
            page = self.get_batch(batch_id, fields=fields, limit=page_size, offset=offset)
            items = page.get("items") or []
            yield from items
            if len(items) < page_size:
                return
            offset += len(items)

    def wait_for_batch(self, batch_id: str, *, poll_seconds: float = 3.0, timeout: float = 900.0) -> dict:
        """Poll until the batch is finished; returns the batch summary."""
        deadline = time.monotonic() + timeout
        while True:
            summary = self.get_batch(batch_id, limit=1)["batch"]
            if summary.get("status") in _DONE or (summary.get("queued", 0) == 0 and summary.get("processing", 0) == 0
                                                  and summary.get("total", 0) > 0):
                return summary
            if time.monotonic() >= deadline:
                raise TimeoutError(f"batch {batch_id} still running after {timeout:.0f}s")
            time.sleep(poll_seconds)

    def job(self, job_id: str, *, fields: Optional[Sequence[str]] = None) -> Any:
        params = {"fields": ",".join(fields)} if fields else None
        return self._request("GET", f"/v1/jobs/{urllib.parse.quote(job_id, safe='')}", params=params)

    # ---------- account and prices ----------

    def account(self) -> dict:
        """Balance and account details. Free."""
        return self._request("GET", "/v1/account")

    def pricing(self) -> dict:
        """Current USD price table. No key needed."""
        return self._request("GET", "/v1/pricing", auth=False)

    def quote(self, action: str = "post", *, urls: Optional[Sequence[str]] = None,
              targets: Optional[Sequence[str]] = None, queries: Optional[Sequence[Query]] = None,
              **extra: Any) -> dict:
        """Free price estimate for a batch before you run it. No key needed."""
        body: dict = {"action": action, **extra}
        if urls is not None:
            body["urls"] = list(urls)
        if targets is not None:
            body["targets"] = list(targets)
        if queries is not None:
            body["queries"] = [dict(q) if isinstance(q, Mapping) else q for q in queries]
        return self._request("POST", "/v1/quote", body=body, auth=False)

    # ---------- plumbing ----------

    def _post_action(self, path: str, body: dict, fields, wait, idempotency_key) -> Any:
        if fields:
            body["fields"] = list(fields)
        if wait is not None:
            body["wait"] = wait
        return self._request("POST", path, body=body, idempotency_key=idempotency_key,
                             text=str(body.get("format", "json")).lower() in _TEXT_FORMATS)

    def _request(self, method: str, path: str, *, body: Optional[dict] = None, params: Optional[dict] = None,
                 idempotency_key: Optional[str] = None, auth: bool = True, text: Optional[bool] = None) -> Any:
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
                raise SocialBatchAPIError(401, "missing_api_key",
                                          "Set SOCIALBATCH_API_KEY or pass api_key=. Get a key at "
                                          "https://socialbatchapi.com/dashboard")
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
        if text or (params and str(params.get("format", "json")).lower() in _TEXT_FORMATS) \
                or not ctype.startswith("application/json"):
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
