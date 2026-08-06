export interface Token { access_token: string; token_type: string; }
export interface Notification {
  id: number; recipient: string; message: string;
  channel: string; status: string; created_at: string;
}
export interface WebhookResult { status?: number; response?: string; error?: string; }
