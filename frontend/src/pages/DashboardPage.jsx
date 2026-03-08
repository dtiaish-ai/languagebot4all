// ── DashboardPage.jsx ────────────────────────────────────────────────────────
import { useEffect } from "react";
import { Link } from "react-router-dom";
import { useAuthStore } from "../utils/authStore";

export default function DashboardPage() {
  const { user, fetchMe, logout } = useAuthStore();

  useEffect(() => { fetchMe(); }, []);

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-2xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">🌍 language4all</h1>
          <button onClick={logout} className="text-sm text-gray-500 hover:text-red-500">
            Log out
          </button>
        </div>

        {user && (
          <div className="bg-white rounded-2xl p-6 shadow mb-6">
            <p className="text-xl font-semibold">Hello, {user.full_name || user.email}!</p>
            <div className="flex gap-6 mt-4 text-center">
              <div>
                <p className="text-2xl font-bold text-blue-600">{user.xp}</p>
                <p className="text-xs text-gray-500">XP Earned</p>
              </div>
              <div>
                <p className="text-2xl font-bold text-orange-500">{user.streak_days}</p>
                <p className="text-xs text-gray-500">Day Streak</p>
              </div>
              <div>
                <p className="text-2xl font-bold text-green-600">
                  {user.telegram_id ? "✓" : "—"}
                </p>
                <p className="text-xs text-gray-500">Telegram Linked</p>
              </div>
            </div>
          </div>
        )}

        <Link
          to="/lessons"
          className="block bg-blue-600 text-white rounded-2xl p-6 shadow text-center text-lg font-semibold hover:bg-blue-700"
        >
          📚 Start Learning German →
        </Link>
      </div>
    </div>
  );
}
