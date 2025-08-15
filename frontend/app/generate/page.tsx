"use client";
import { useState } from "react";

export default function GeneratePage() {
  const [userId, setUserId] = useState<number>(1);
  const [topic, setTopic] = useState<string>("");
  const [format, setFormat] = useState<string>("text");
  const [language, setLanguage] = useState<string>("en");
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState<boolean>(false);

  const onGenerate = async () => {
    setLoading(true);
    try {
      const res = await fetch("http://localhost:8000/api/content/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id: userId, topic, format, language }),
      });
      const data = await res.json();
      setResult(data);
    } catch (e) {
      console.error(e);
      setResult({ error: String(e) });
    } finally {
      setLoading(false);
    }
  };

  return (
    <main style={{ padding: 24 }}>
      <h2>Generate Content</h2>
      <div style={{ display: 'grid', gap: 12, maxWidth: 600 }}>
        <label>User ID <input type="number" value={userId} onChange={e => setUserId(Number(e.target.value))} /></label>
        <label>Topic <input value={topic} onChange={e => setTopic(e.target.value)} placeholder="optional" /></label>
        <label>Format 
          <select value={format} onChange={e => setFormat(e.target.value)}>
            <option value="text">Text</option>
            <option value="article">Article</option>
            <option value="carousel">Carousel</option>
          </select>
        </label>
        <label>Language <input value={language} onChange={e => setLanguage(e.target.value)} /></label>
        <button onClick={onGenerate} disabled={loading}>{loading ? 'Generating…' : 'Generate'}</button>
      </div>
      {result && (
        <pre style={{ marginTop: 16, whiteSpace: 'pre-wrap' }}>{JSON.stringify(result, null, 2)}</pre>
      )}
    </main>
  );
}
