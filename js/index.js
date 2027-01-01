// JavaScript client for SocialBatchAPI.
// Batch public posts, creator profiles, comments, keyword search results, and optional video
// transcripts across 16 global and Chinese social media platforms through one REST API.
// Use pricing() for per-platform rates. Failed items in an accepted batch cost zero.
// Docs: https://socialbatchapi.com/docs   No dependencies; needs Node.js 18+ (global fetch) or a browser-like runtime.

export const DEFAULT_BASE_URL = "https://socialbatchapi.com";
export const VERSION = "0.2.4";
export const PLATFORMS = Object.freeze([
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
]);

const USER_AGENT = `socialbatchapi-js/${VERSION}`;
const TEXT_FORMATS = new Set(["markdown", "jsonl", "csv"]);
const DONE = new Set(["completed", "failed", "cancelled"]);

export class SocialBatchAPIError extends Error {
  /** @param {number} status @param {string} code @param {string} message @param {unknown} body */
  constructor(status, code, message, body) {
    super(`${status} ${code}: ${message}`);
    this.name = "SocialBatchAPIError";
    this.status = status;
    this.code = code;
    this.body = body;
  }
}

export class SocialBatchAPI {
  /**
   * @param {{apiKey?: string, baseUrl?: string, timeoutMs?: number, fetch?: typeof fetch}} [opts]
   * apiKey defaults to process.env.SOCIALBATCH_API_KEY. Only quote() and pricing() work without a key.
   * Accounts that have never topped up can send up to 20 items per request and 100 in any 60 minutes.
   * The larger limits below apply after a top-up.
   */
  constructor(opts = {}) {
    const env = typeof process !== "undefined" && process.env ? process.env : {};
    this.apiKey = (opts.apiKey ?? env.SOCIALBATCH_API_KEY ?? "").trim();
    this.baseUrl = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\/+$/, "");
    this.timeoutMs = opts.timeoutMs ?? 120_000;
    this._fetch = opts.fetch ?? globalThis.fetch;
  }

  /**
   * Public post or video details (1–1,000 links across any mix of the 16 supported platforms).
   * Call pricing() for current rates. JSON responses include batch.charged_credits and item.charged_credits.
   */
  posts(urls, { includeTranscript = false, format = "json", fields, wait, idempotencyKey, ...extra } = {}) {
    return this._action("/v1/posts", { urls, include_transcript: includeTranscript, format, ...extra }, fields, wait, idempotencyKey);
  }

  /**
   * Public creator profiles, optionally with recent posts (1–100 targets).
   * Target: profile URL or "platform:handle". Profile + posts is billed per delivered page. Page size differs by platform, see pricing().
   */
  profiles(targets, { includePosts = true, limit, format = "json", fields, wait, idempotencyKey, ...extra } = {}) {
    const body = { targets, include_posts: includePosts, format, ...extra };
    if (limit !== undefined) body.limit = limit;
    return this._action("/v1/profiles", body, fields, wait, idempotencyKey);
  }

  /** Public comments on posts (1–200 URLs), billed per delivered page (size differs by platform). */
  comments(urls, { limit, sort, format = "json", fields, wait, idempotencyKey, ...extra } = {}) {
    const body = { urls, format, ...extra };
    if (limit !== undefined) body.limit = limit;
    if (sort !== undefined) body.sort = sort;
    return this._action("/v1/comments", body, fields, wait, idempotencyKey);
  }

  /** Keyword search across active platforms in PLATFORMS (1–50 queries), billed per delivered page (size differs by platform). */
  search(queries, { limit, sort, format = "json", fields, wait, idempotencyKey, ...extra } = {}) {
    const body = { queries, format, ...extra };
    if (limit !== undefined) body.limit = limit;
    if (sort !== undefined) body.sort = sort;
    return this._action("/v1/search", body, fields, wait, idempotencyKey);
  }

  /**
   * Queue a batch without waiting. action: post | profile | comments | search | xingtu | pugongying.
   * For xingtu (Douyin creators) and pugongying (Xiaohongshu creators) also pass dataset, and params if needed.
   */
  createBatch(action, { urls, targets, queries, webhookUrl, idempotencyKey, ...extra } = {}) {
    const body = { action, ...extra };
    if (urls) body.urls = urls;
    if (targets) body.targets = targets;
    if (queries) body.queries = queries;
    if (webhookUrl) body.webhook_url = webhookUrl;
    return this._request("POST", "/v1/batches", { body, idempotencyKey });
  }

  /** One page of a batch's status and results (limit 1–500; includes batch.charged_credits). */
  getBatch(batchId, { format = "json", fields, limit = 100, offset = 0 } = {}) {
    const params = { format, limit, offset };
    if (fields) params.fields = fields.join(",");
    return this._request("GET", `/v1/batches/${encodeURIComponent(batchId)}`, { params, text: TEXT_FORMATS.has(format) });
  }

  /** Every item of a batch, page by page (each item includes charged_credits). */
  async *iterBatchItems(batchId, { fields, pageSize = 500 } = {}) {
    for (let offset = 0; ; ) {
      const page = await this.getBatch(batchId, { fields, limit: pageSize, offset });
      const items = page.items ?? [];
      yield* items;
      if (items.length < pageSize) return;
      offset += items.length;
    }
  }

  /** Poll until the batch is finished; resolves to the batch summary (including charged_credits). */
  async waitForBatch(batchId, { pollMs = 3000, timeoutMs = 900_000 } = {}) {
    const deadline = Date.now() + timeoutMs;
    for (;;) {
      const { batch } = await this.getBatch(batchId, { limit: 1 });
      if (DONE.has(batch.status) || (batch.total > 0 && !batch.queued && !batch.processing)) return batch;
      if (Date.now() >= deadline) throw new Error(`batch ${batchId} still running after ${timeoutMs} ms`);
      await new Promise((r) => setTimeout(r, pollMs));
    }
  }

  /** Retrieve a single job item by ID (includes charged_credits and result). */
  job(jobId, { fields } = {}) {
    return this._request("GET", `/v1/jobs/${encodeURIComponent(jobId)}`, { params: fields ? { fields: fields.join(",") } : undefined });
  }

  /** Credit balance (balance_credits, reserved_credits, available_credits) and account limits. Free. */
  account() {
    return this._request("GET", "/v1/account");
  }

  /** Live 16-platform credit price sheet ($1 = 10,000 credits, 1 credit = $0.0001). No key needed. */
  pricing() {
    return this._request("GET", "/v1/pricing", { auth: false });
  }

  /** Zero-cost credit estimate (estimated_total_credits, reserved_total_credits) before running a batch. No key needed. */
  quote(action = "post", { urls, targets, queries, ...extra } = {}) {
    const body = { action, ...extra };
    if (urls) body.urls = urls;
    if (targets) body.targets = targets;
    if (queries) body.queries = queries;
    return this._request("POST", "/v1/quote", { body, auth: false });
  }

  _action(path, body, fields, wait, idempotencyKey) {
    if (fields) body.fields = fields;
    if (wait !== undefined) body.wait = wait;
    return this._request("POST", path, { body, idempotencyKey, text: TEXT_FORMATS.has(String(body.format).toLowerCase()) });
  }

  async _request(method, path, { body, params, idempotencyKey, auth = true, text = false } = {}) {
    let url = this.baseUrl + path;
    if (params) {
      const qs = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined && v !== null).map(([k, v]) => [k, String(v)]));
      url += `?${qs}`;
    }
    const headers = { Accept: "application/json", "User-Agent": USER_AGENT };
    if (body !== undefined) headers["Content-Type"] = "application/json";
    if (auth) {
      if (!this.apiKey) {
        throw new SocialBatchAPIError(
          401,
          "missing_api_key",
          "Set SOCIALBATCH_API_KEY or pass { apiKey }. Get a key at https://socialbatchapi.com/console",
        );
      }
      headers.Authorization = `Bearer ${this.apiKey}`;
    }
    if (idempotencyKey) headers["Idempotency-Key"] = idempotencyKey;
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), this.timeoutMs);
    let res;
    try {
      res = await this._fetch(url, { method, headers, body: body === undefined ? undefined : JSON.stringify(body), signal: ctrl.signal });
    } finally {
      clearTimeout(timer);
    }
    const raw = await res.text();
    if (!res.ok) throw errorFrom(res.status, raw);
    const ctype = res.headers.get("content-type") ?? "";
    if (text || !ctype.startsWith("application/json")) return raw;
    return raw ? JSON.parse(raw) : null;
  }
}

function errorFrom(status, raw) {
  let body;
  try {
    body = JSON.parse(raw);
  } catch {
    return new SocialBatchAPIError(status, "http_error", raw.slice(0, 300) || `HTTP ${status}`, raw);
  }
  const err = body?.detail?.error ?? body?.error;
  if (err && typeof err === "object") return new SocialBatchAPIError(status, String(err.code ?? "error"), String(err.message ?? ""), body);
  return new SocialBatchAPIError(status, "error", raw.slice(0, 300), body);
}

export default SocialBatchAPI;
