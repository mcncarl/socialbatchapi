export declare const DEFAULT_BASE_URL: string;

export declare class SocialBatchAPIError extends Error {
  status: number;
  code: string;
  body: unknown;
}

export type Format = "json" | "markdown" | "jsonl" | "csv";
export interface SearchQuery { platform: string; query: string; [k: string]: unknown }
interface Common { format?: Format; fields?: string[]; wait?: boolean; idempotencyKey?: string; [k: string]: unknown }

export interface BatchSummary {
  id: string;
  action: string;
  status: string;
  total: number;
  completed: number;
  failed: number;
  queued: number;
  processing: number;
  charged_usd: number;
  created_at: string;
  completed_at?: string | null;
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
  createBatch(action: "post" | "profile" | "comments" | "search", opts?: { urls?: string[]; targets?: string[]; queries?: SearchQuery[]; webhookUrl?: string; idempotencyKey?: string; [k: string]: unknown }): Promise<any>;
  getBatch(batchId: string, opts?: { format?: Format; fields?: string[]; limit?: number; offset?: number }): Promise<any>;
  iterBatchItems(batchId: string, opts?: { fields?: string[]; pageSize?: number }): AsyncGenerator<Record<string, unknown>>;
  waitForBatch(batchId: string, opts?: { pollMs?: number; timeoutMs?: number }): Promise<BatchSummary>;
  job(jobId: string, opts?: { fields?: string[] }): Promise<any>;
  account(): Promise<any>;
  pricing(): Promise<any>;
  quote(action?: "post" | "profile" | "comments" | "search", opts?: { urls?: string[]; targets?: string[]; queries?: SearchQuery[]; [k: string]: unknown }): Promise<any>;
}

export default SocialBatchAPI;
