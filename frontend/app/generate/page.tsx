"use client";
import { useState } from "react";

export default function GeneratePage() {
  const [userId, setUserId] = useState<number>(1);
  const [topic, setTopic] = useState<string>("");
  const [format, setFormat] = useState<string>("text");
  const [language, setLanguage] = useState<string>("en");
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [actionMsg, setActionMsg] = useState<string>("");

  const onGenerate = async () => {
    setLoading(true);
    setActionMsg("");
    try {
      const res = await fetch("/backend/api/content/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id: userId, topic, format, language }),
      });
      const data = await res.json();
      setResult(data);
    } catch (e: any) {
      setResult({ error: String(e) });
    } finally {
      setLoading(false);
    }
  };

  const schedule = async (minutesFromNow: number) => {
    if (!result?.id) return;
    setActionMsg("");
    const when = new Date(Date.now() + minutesFromNow * 60_000)
      .toISOString()
      .slice(0, 19);
    try {
      const res = await fetch(`/backend/api/content/${result.id}/schedule`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scheduled_for: when }),
      });
      const data = await res.json();
      if (data?.id) setActionMsg(`Scheduled for ${new Date(data.scheduled_for).toLocaleString()}`);
      else setActionMsg("Could not schedule");
    } catch (e: any) {
      setActionMsg(String(e));
    }
  };

  const copyToClipboard = async () => {
    if (!result?.body) return;
    try {
      await navigator.clipboard.writeText(result.body as string);
      setActionMsg("Copied body to clipboard");
    } catch {
      setActionMsg("Copy failed");
    }
  };

  return (
    <section className="stack gap-lg">
      <h2>Generate Content</h2>
      <div className="card stack gap-lg" style={{ maxWidth: 720 }}>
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
        <div className="row gap-sm">
          <button onClick={onGenerate} disabled={loading}>{loading ? 'Generating…' : 'Generate'}</button>
          <button disabled={!result?.id} onClick={() => schedule(5)}>Schedule in 5 min</button>
          <button disabled={!result?.id} onClick={() => schedule(0)}>Post now</button>
          <button disabled={!result?.body} onClick={copyToClipboard}>Copy body</button>
          {actionMsg && <span className="muted">{actionMsg}</span>}
        </div>
      </div>

      {result && (
        <div className="card">
          <pre style={{ whiteSpace: 'pre-wrap' }}>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </section>
  );
}
