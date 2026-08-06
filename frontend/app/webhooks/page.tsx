"use client";
import { useState } from "react";
import { notificationService } from "@/services/notificationService";

export default function WebhooksPage() {
  const [url, setUrl] = useState("http://localhost:8000/health");
  const [payload, setPayload] = useState('{"event":"test"}');
  const [result, setResult] = useState("");

  const test = async () => {
    try {
      const parsed = JSON.parse(payload);
      const data = await notificationService.testWebhook(url, parsed);
      setResult(JSON.stringify(data, null, 2));
    } catch (e: any) { setResult(e.message); }
  };

  return (
    <div className="max-w-xl space-y-4">
      <h1 className="text-2xl font-bold">🔗 Test Webhook</h1>
      <div className="bg-yellow-900/30 border border-yellow-700 rounded p-3 text-sm text-yellow-300">
        ⚠️ Demo SSRF Bug: thử nhập <code>http://169.254.169.254/latest/meta-data/</code> hoặc <code>http://localhost:5432/</code>
      </div>
      <input value={url} onChange={e=>setUrl(e.target.value)} placeholder="Webhook URL"
        className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2"/>
      <textarea rows={4} value={payload} onChange={e=>setPayload(e.target.value)} placeholder="JSON payload"
        className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 font-mono text-sm"/>
      <button onClick={test} className="bg-blue-600 hover:bg-blue-700 px-6 py-2 rounded text-white">Gửi Request</button>
      {result && <pre className="bg-gray-800 border border-gray-700 rounded p-4 text-xs overflow-x-auto">{result}</pre>}
    </div>
  );
}
