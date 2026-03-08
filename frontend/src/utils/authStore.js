import { create } from "zustand";
import api from "./api";

export const useAuthStore = create((set) => ({
  token: localStorage.getItem("token") || null,
  user: null,

  login: async (email, password) => {
    const { data } = await api.post("/auth/login", { email, password });
    localStorage.setItem("token", data.access_token);
    set({ token: data.access_token });
  },

  register: async (email, password, full_name) => {
    const { data } = await api.post("/auth/register", { email, password, full_name });
    localStorage.setItem("token", data.access_token);
    set({ token: data.access_token });
  },

  logout: () => {
    localStorage.removeItem("token");
    set({ token: null, user: null });
  },

  fetchMe: async () => {
    const { data } = await api.get("/users/me");
    set({ user: data });
  },
}));
