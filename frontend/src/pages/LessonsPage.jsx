import { useEffect, useState } from "react";
import api from "../utils/api";

export default function LessonsPage() {
  const [lessons, setLessons] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/lessons?language=de")
      .then((r) => setLessons(r.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const levelColors = { A1: "bg-green-100 text-green-700", A2: "bg-blue-100 text-blue-700",
    B1: "bg-yellow-100 text-yellow-700", B2: "bg-orange-100 text-orange-700" };

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-2xl font-bold mb-6">🇩🇪 German Lessons</h1>
        {loading ? (
          <p className="text-gray-400">Loading lessons…</p>
        ) : lessons.length === 0 ? (
          <p className="text-gray-400">No lessons published yet. Check back soon!</p>
        ) : (
          <div className="space-y-4">
            {lessons.map((lesson) => (
              <div key={lesson.id} className="bg-white rounded-xl p-5 shadow flex justify-between items-center">
                <div>
                  <span className={`text-xs font-bold px-2 py-1 rounded-full ${levelColors[lesson.level] || "bg-gray-100 text-gray-600"}`}>
                    {lesson.level}
                  </span>
                  <p className="font-semibold mt-1">{lesson.title}</p>
                  {lesson.description && <p className="text-sm text-gray-500">{lesson.description}</p>}
                </div>
                <button className="bg-blue-600 text-white rounded-lg px-4 py-2 text-sm font-semibold">
                  Start →
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
