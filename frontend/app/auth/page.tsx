"use client";
import { useState } from "react";
import axios from "axios";
import { useAuthStore } from "@/stores/authStore";

export default function AuthPage() {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("admin123");
  const [username, setUsername] = useState("");
  const [tab, setTab] = useState<"login"|"register">("login");
  const [msg, setMsg] = useState("");
  const { setAuth } = useAuthStore();

  const login = async () => {
    try {
      const { data } = await axios.post("http://localhost:8000/api/v1/auth/login",
        { username: email, email, password });
      setAuth(data.access_token); setMsg("Đăng nhập thành công!");
    } catch { setMsg("Sai thông tin"); }
  };

  return (
    <div className="max-w-md mx-auto space-y-4">
      <div className="text-sm text-gray-400 bg-gray-800 rounded p-3">
        Tài khoản mặc định: <b>admin@example.com / admin123</b>
      </div>
      <div className="flex gap-2">
        {(["login","register"] as const).map(t => (
          <button key={t} onClick={()=>setTab(t)}
            className={`px-4 py-2 rounded text-sm ${tab===t?"bg-blue-600 text-white":"bg-gray-700"}`}>
            {t==="login"?"Đăng nhập":"Đăng ký"}
          </button>
        ))}
      </div>
      <div className="space-y-3">
        {tab==="register" && <input value={username} onChange={e=>setUsername(e.target.value)} placeholder="Username"
          className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2"/>}
        <input value={email} onChange={e=>setEmail(e.target.value)} placeholder="Email"
          className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2"/>
        <input type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="Mật khẩu"
          className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2"/>
        <button onClick={login} className="w-full bg-blue-600 hover:bg-blue-700 py-2 rounded text-white">
          {tab==="login"?"Đăng nhập":"Đăng ký"}
        </button>
      </div>
      {msg && <p className="text-yellow-400 text-sm">{msg}</p>}
    </div>
  );
}
