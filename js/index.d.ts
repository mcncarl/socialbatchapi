export declare const DEFAULT_BASE_URL: string;
export declare const VERSION: string;

export type Platform =
  | "tiktok"
  | "instagram"
  | "youtube"
  | "threads"
  | "facebook"
  | "x"
  | "reddit"
  | "linkedin"
  | "douyin"
  | "xiaohongshu"
  | "bilibili"
  | "weibo"
  | "wechat_channels"
  | "wechat_mp"
  | "kuaishou"
  | "zhihu";

export declare const PLATFORMS: readonly Platform[];

export declare class SocialBatchAPIError extends Error {
  status: number;
  code: string;
  body: unknown;
}

export type Action = "post" | "profile" | "comments" | "search" | "xingtu" | "pugongying";
export type Format = "json" | "markdown" | "markdown_full" | "jsonl" | "csv" | "csv_items";

export interface SearchQuery {
  platform: Platform | (string & {});
  query: string;
  [k: string]: unknown;
}

interface Common {
  format?: Format;
  fields?: string[];
  wait?: boolean;
  idempotencyKey?: string;
  [k: string]: unknown;
}

export interface BatchSummary {
  id: string;
  action: Action | string;
  status: string;
  total: number;
  completed: number;
  failed: number;
  queued: number;
  processing: number;
  charged_credits: number;
  charged_usd: number;
  created_at: string;
  completed_at?: string | null;
  [k: string]: unknown;
}

export interface BatchItem {
  id: string;
  action: Action | string;
  platform: Platform | string;
  target: string;
  status: string;
  charged_credits: number;
  charged_usd: number;
  batch_id?: string;
  result?: Record<string, unknown> | null;
  error_code?: string;
  [k: string]: unknown;
}

export interface BatchResponse {
  batch: BatchSummary;
  items?: BatchItem[];
  offset?: number;
  limit?: number;
  [k: string]: unknown;
}

export interface AccountInfo {
  user_id: string;
  tier: string;
  balance_credits: number;
  reserved_credits: number;
  available_credits: number;
  balance_usd: number;
  reserved_usd: number;
  available_usd: number;
  rate_limit_per_min?: number;
  batch_limits?: Record<string, number>;
  [k: string]: unknown;
}

export declare class SocialBatchAPI {
  constructor(opts?: { apiKey?: string; baseUrl?: string; timeoutMs?: number; fetch?: typeof fetch });
  apiKey: string;
  baseUrl: string;
  posts(urls: string[], opts?: Common & { includeTranscript?: boolean }): Promise<any>;
  profiles(targets: string[], opts?: Common & { includePosts?: boolean; limit?: number }): Promise<any>;
  comments(urls: string[], opts?: Common & { limit?: number; sort?: string }): Promise<any>;
  search(queries: SearchQuery[], opts?: Common & { limit?: number; sort?: string }): Promise<any>;
  createBatch(
    action: Action,
    opts?: { urls?: string[]; targets?: string[]; queries?: SearchQuery[]; webhookUrl?: string; idempotencyKey?: string; [k: string]: unknown },
  ): Promise<BatchResponse>;
  getBatch(batchId: string, opts?: { format?: Format; fields?: string[]; limit?: number; offset?: number }): Promise<any>;
  iterBatchItems(batchId: string, opts?: { fields?: string[]; pageSize?: number }): AsyncGenerator<BatchItem>;
  waitForBatch(batchId: string, opts?: { pollMs?: number; timeoutMs?: number }): Promise<BatchSummary>;
  job(jobId: string, opts?: { fields?: string[] }): Promise<BatchItem>;
  account(): Promise<AccountInfo>;
  pricing(): Promise<any>;
  quote(action?: Action, opts?: { urls?: string[]; targets?: string[]; queries?: SearchQuery[]; [k: string]: unknown }): Promise<any>;
}

export default SocialBatchAPI;
