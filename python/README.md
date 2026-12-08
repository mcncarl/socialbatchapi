# socialbatchapi (Python)

Python client for [SocialBatchAPI](https://socialbatchapi.com) (Social Batch API): public posts, creator profiles, comments, keyword search and optional transcripts from 11 global and Chinese social platforms. Standard library only, Python 3.8+.

## Install

```bash
pip install socialbatchapi
```

Get an API key at [socialbatchapi.com/dashboard](https://socialbatchapi.com/dashboard) (eligible new accounts get $0.20 free credit) and save it as `SOCIALBATCH_API_KEY`.

## Use

```python
from socialbatchapi import SocialBatchAPI, SocialBatchAPIError

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY; or SocialBatchAPI("sb_live_...")

# Free: price sheet and cost estimate (no key needed)
sb.pricing()
sb.quote("post", urls=["https://www.youtube.com/watch?v=M7lc1UVf-VE"])

# Posts and videos, 1–1,000 links, platforms can be mixed
res = sb.posts(
    ["https://www.tiktok.com/@creator/video/742891034819201", "https://www.youtube.com/watch?v=M7lc1UVf-VE"],
    include_transcript=True,
    fields=["url", "title", "stats", "transcript.text"],
)

# Profiles with recent posts, comments, keyword search
sb.profiles(["tiktok:@creator", "https://www.douyin.com/user/MS4wLjABAAAAexample"], limit=10)
sb.comments(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], limit=50, sort="popular")
sb.search([{"platform": "bilibili", "query": "AI workflow"}, {"platform": "x", "query": "MCP"}], limit=20)

# Markdown output for LLM context
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))

# Large jobs: create a batch, wait, then page through items
created = sb.create_batch("post", urls=[...], webhook_url="https://example.com/hook")
batch_id = created["batch"]["id"]  # starts with bat_
sb.wait_for_batch(batch_id)
for item in sb.iter_batch_items(batch_id, fields=["url", "stats"]):
    print(item)

# Balance
sb.account()
```

Every data method also accepts `idempotency_key=` for safe retries and passes any extra keyword arguments through to the API.

## Errors

Request errors raise `SocialBatchAPIError` with `.status`, `.code`, `.message` and the raw `.body`. Calling a paid method without a key raises before any request is sent. Item-level failures do not raise: the item comes back with `status: "failed"` and costs $0.00.

## Test

From a clone of [the repository](https://github.com/mcncarl/socialbatchapi):

```bash
cd python && python -m unittest discover -s tests -v
```

The offline tests use a local recorder server. Set `SOCIALBATCH_TEST_URL` and `SOCIALBATCH_TEST_KEY` to also run the live tests against a server you control.

## License

MIT. See [LICENSE](https://github.com/mcncarl/socialbatchapi/blob/main/LICENSE). Source, MCP configs and an agent skill: https://github.com/mcncarl/socialbatchapi
