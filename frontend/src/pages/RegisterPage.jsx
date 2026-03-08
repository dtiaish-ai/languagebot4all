// ── RegisterPage.jsx ─────────────────────────────────────────────────────────
import { useState } from "react";
import { useAuthStore } from "../utils/authStore";
import { useNavigate, Link } from "react-router-dom";

export default function RegisterPage() {
  const [form, setForm] = useState({ email: "", password: "", full_name: "" });
  const [error, setError] = useState(null);
  const register = useAuthStore((s) => s.register);
  const navigate = useNavigate();

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    try {
      await register(form.email, form.password, form.full_name);
      navigate("/dashboard");
    } catch {
      setError("Registration failed. Email may already be in use.");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="bg-white p-8 rounded-2xl shadow w-full max-w-sm">
        <h1 className="text-2xl font-bold mb-6 text-center">🌍 Create Account</h1>
        <form onSubmit={handleSubmit} className="space-y-4">
          <input type="text" placeholder="Full Name" value={form.full_name} onChange={update("full_name")}
            className="w-full border rounded-lg p-3 text-sm" />
          <input type="email" placeholder="Email" required value={form.email} onChange={update("email")}
            className="w-full border rounded-lg p-3 text-sm" />
          <input type="password" placeholder="Password" required value={form.password} onChange={update("password")}
            className="w-full border rounded-lg p-3 text-sm" />
          {error && <p className="text-red-500 text-sm">{error}</p>}
          <button type="submit" className="w-full bg-blue-600 text-white rounded-lg p-3 font-semibold">
            Create Account
          </button>
        </form>
        <p className="text-center text-sm mt-4 text-gray-500">
          Already have an account? <Link to="/login" className="text-blue-600">Log In</Link>
        </p>
      </div>
    </div>
  );
}
