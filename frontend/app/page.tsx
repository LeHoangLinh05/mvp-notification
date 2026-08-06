"use client";
import { useEffect, useState } from "react";
import { notificationService } from "@/services/notificationService";
import { Notification } from "@/types";

export default function HomePage() {
  const [notifications, setNotifications] = useState<Notification[]>([]);
  const [recipient, setRecipient] = useState("");
  const [message, setMessage] = useState("");
  const [channel, setChannel] = useState("email");
  const [phone, setPhone] = useState("");
  const [otpResult, setOtpResult] = useState("");
  const [msg, setMsg] = useState("");

  useEffect(() => {
    notificationService.getAll().then(setNotifications).catch(() => {});
  }, []);

  const send = async () => {
    try {
      await notificationService.send(recipient, message, channel);
      setMsg("Đã gửi thông báo!"); notificationService.getAll().then(setNotifications);
    } catch { setMsg("Thất bại — hãy đăng nhập"); }
  };

  const sendOtp = async () => {
    const result = await notificationService.sendOtp(phone);
    setOtpResult(JSON.stringify(result));
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div className="space-y-4">
        <div className="bg-gray-800 border border-gray-700 rounded-lg p-5 space-y-3">
          <h2 className="text-lg font-semibold">📤 Gửi Notification</h2>
          <input value={recipient} onChange={e=>setRecipient(e.target.value)} placeholder="Recipient (email/phone)"
            className="w-full bg-gray-700 border border-gray-600 rounded px-3 py-2 text-sm"/>
          <textarea rows={3} value={message} onChange={e=>setMessage(e.target.value)} placeholder="Nội dung..."
            className="w-full bg-gray-700 border border-gray-600 rounded px-3 py-2 text-sm"/>
          <select value={channel} onChange={e=>setChannel(e.target.value)}
            className="w-full bg-gray-700 border border-gray-600 rounded px-3 py-2 text-sm">
            <option>email</option><option>sms</option><option>push</option>
          </select>
          <button onClick={send} className="w-full bg-blue-600 hover:bg-blue-700 py-2 rounded text-sm text-white">Gửi</button>
          {msg && <p className="text-yellow-400 text-xs">{msg}</p>}
        </div>

        <div className="bg-gray-800 border border-gray-700 rounded-lg p-5 space-y-3">
          <h2 className="text-lg font-semibold">📱 Gửi OTP (Rate Limit demo)</h2>
          <input value={phone} onChange={e=>setPhone(e.target.value)} placeholder="Số điện thoại"
            className="w-full bg-gray-700 border border-gray-600 rounded px-3 py-2 text-sm"/>
          <button onClick={sendOtp} className="w-full bg-green-600 hover:bg-green-700 py-2 rounded text-sm text-white">Gửi OTP</button>
          {otpResult && <pre className="text-xs text-yellow-400 bg-gray-900 p-2 rounded">{otpResult}</pre>}
        </div>
      </div>

      <div className="bg-gray-800 border border-gray-700 rounded-lg p-5">
        <h2 className="text-lg font-semibold mb-3">📋 Lịch sử ({notifications.length})</h2>
        <div className="space-y-2 max-h-96 overflow-y-auto">
          {notifications.map(n => (
            <div key={n.id} className="border border-gray-700 rounded p-3 text-sm">
              <div className="flex justify-between">
                <span className="text-blue-400">{n.recipient}</span>
                <span className={`text-xs ${n.status==="sent"?"text-green-400":"text-yellow-400"}`}>{n.status}</span>
              </div>
              <p className="text-gray-300 mt-1">{n.message.slice(0, 60)}</p>
              <p className="text-gray-500 text-xs mt-1">{n.channel} • {new Date(n.created_at).toLocaleString("vi-VN")}</p>
            </div>
          ))}
          {notifications.length === 0 && <p className="text-gray-500 text-sm">Chưa có thông báo nào</p>}
        </div>
      </div>
    </div>
  );
}
