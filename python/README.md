# socialbatchapi (Python)

Python client for [SocialBatchAPI](https://socialbatchapi.com): batch public posts, creator profiles, comments, keyword search, and optional video transcripts across 16 global and Chinese social media platforms. Standard library only, Python 3.9+.

## Supported platforms (16)

- **Global (8):** `tiktok`, `instagram`, `youtube`, `threads`, `facebook`, `x`, `reddit`, `linkedin`
- **Chinese (8):** `douyin`, `xiaohongshu`, `bilibili`, `weibo`, `wechat_channels`, `wechat_mp`, `kuaishou`, `zhihu`

## Credit pricing (`$1 = 10,000 credits`, `1 credit = $0.0001`)

- Check the [platform rates](https://github.com/mcncarl/socialbatchapi/blob/main/docs/platforms.md) before starting a new batch. Previously accepted batches retain their original prices.
- Posts and profile-only lookups are billed per item. Use `pricing()` for current platform rates and `quote()` for a free estimate.
- WeChat Official Accounts support article content (275 credits), engagement metrics (260) and top-level comments (315) per article. Only delivered products are charged. Empty comments are free. Nested replies are excluded. Use [REST](https://socialbatchapi.com/docs/wechat-mp/profiles) with `products` to include discovery and automatic paging for 4–100 articles per account.
- Except for WeChat article products and comments, profiles with recent posts, comments and search use pages of 20. Platform caps apply before rounding up the number of pages to reserve. Charges cover the pages delivered, with a minimum of one page for every successful item, including empty results.
- Captions and ready-made provider transcripts use a flat platform add-on. Audio transcription by SocialBatchAPI costs 50 credits per started minute. For Xiaohongshu audio transcription, add 260 credits once per video for media retrieval.
- Failed items in an accepted batch cost `0 credits`
- Free trial: eligible new accounts receive `5,000 credits` (`$0.50`), no card required. The [sign-up page](https://socialbatchapi.com/console) shows which sign-in options qualify
- See [live prices](https://socialbatchapi.com/v1/pricing), [top-up options](https://socialbatchapi.com/pricing) and [platform status](https://socialbatchapi.com/v1/status). Prepaid credits never expire. Top-ups are non-refundable except where required by law.

## Install

```bash
pip install socialbatchapi
```

Get an API key at [socialbatchapi.com/console](https://socialbatchapi.com/console) and save it as `SOCIALBATCH_API_KEY`.

## Use

```python
from socialbatchapi import PLATFORMS, SocialBatchAPI, SocialBatchAPIError

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY; or SocialBatchAPI("sb_live_...")

# Free: live 16-platform credit price sheet and zero-cost batch quote (no key needed)
price_sheet = sb.pricing()
estimate = sb.quote("post", urls=["https://www.youtube.com/watch?v=M7lc1UVf-VE"])
print(estimate["estimated_total_credits"])

# Posts and videos, 1–1,000 links, platforms can be mixed
res = sb.posts(
    ["https://www.tiktok.com/@creator/video/742891034819201", "https://www.youtube.com/watch?v=M7lc1UVf-VE"],
    include_transcript=True,
    fields=["url", "title", "stats", "transcript.text"],
)
print(res["batch"]["charged_credits"])

# Profiles with recent posts, comments, keyword search
sb.profiles(["tiktok:@creator", "https://www.douyin.com/user/MS4wLjABAAAAexample"], limit=20)
sb.comments(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], limit=40, sort="popular")
sb.search([{"platform": "bilibili", "query": "AI workflow"}, {"platform": "x", "query": "MCP"}], limit=20)

# Markdown output for LLM context
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))

# Large jobs: create a batch, wait, then page through items
created = sb.create_batch("post", urls=["https://x.com/a/status/1"], webhook_url="https://example.com/hook")
batch_id = created["batch"]["id"]  # starts with bat_
summary = sb.wait_for_batch(batch_id)
print(summary["charged_credits"])
for item in sb.iter_batch_items(batch_id, fields=["url", "stats"]):
    print(item["charged_credits"], item)

# Credit balance (free)
acct = sb.account()
print(acct["available_credits"])
```

Every data method also accepts `idempotency_key=` for safe retries and passes any extra keyword arguments through to the API.

## Errors

Request errors raise `SocialBatchAPIError` with `.status`, `.code`, `.message`, and the raw `.body`. Calling a paid method without a key raises before any request is sent. Item-level failures do not raise: the item comes back with `status: "failed"` and `charged_credits: 0`.

## Test

From a clone of [the repository](https://github.com/mcncarl/socialbatchapi):

```bash
cd python && python -m unittest discover -s tests -v
```

The offline tests use a local recorder server. Set `SOCIALBATCH_TEST_URL` and `SOCIALBATCH_TEST_KEY` to also run live verification against an account you control.

## License

MIT. See [LICENSE](https://github.com/mcncarl/socialbatchapi/blob/main/LICENSE). Source, MCP server configs, and agent skill: https://github.com/mcncarl/socialbatchapi
