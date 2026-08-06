import { apiClient } from "./apiClient";
import { Notification, WebhookResult } from "@/types";

export const notificationService = {
  async getAll(): Promise<Notification[]> {
    const { data } = await apiClient.get<Notification[]>("/notifications/");
    return data;
  },
  async send(recipient: string, message: string, channel: string, idempotency_key?: string) {
    const { data } = await apiClient.post("/notifications/send",
      { recipient, message, channel, idempotency_key });
    return data;
  },
  async sendOtp(phone: string) {
    const { data } = await apiClient.post("/notifications/otp/send", { phone });
    return data;
  },
  async testWebhook(webhook_url: string, payload: object): Promise<WebhookResult> {
    const { data } = await apiClient.post<WebhookResult>("/webhooks/test", { webhook_url, payload });
    return data;
  },
};
