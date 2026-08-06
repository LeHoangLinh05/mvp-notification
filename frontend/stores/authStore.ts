import { create } from "zustand";
interface AuthState { token: string | null; setAuth: (t: string) => void; logout: () => void; }
export const useAuthStore = create<AuthState>((set) => ({
  token: typeof window !== "undefined" ? localStorage.getItem("access_token") : null,
  setAuth: (token) => { localStorage.setItem("access_token", token); set({ token }); },
  logout: () => { localStorage.clear(); set({ token: null }); },
}));
