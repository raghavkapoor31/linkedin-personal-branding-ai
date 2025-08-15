"use client";
import useSWR from "swr";

const fetcher = (url: string) => fetch(url).then(res => res.json());

export default function AnalyticsPage() {
  const { data, error } = useSWR("/backend/api/analytics/summary", fetcher, { refreshInterval: 8000 });

  if (error) return <section className="stack gap-lg"><h2>Analytics</h2><div className="card">Error loading analytics.</div></section>;

  return (
    <section className="stack gap-lg">
      <h2>Analytics</h2>
      <div className="card" style={{ display:'grid', gridTemplateColumns:'repeat(4, minmax(0, 1fr))', gap:'12px' }}>
        <Metric label="Total posts" value={data?.total_posts ?? 0} />
        <Metric label="Posted" value={data?.posted ?? 0} />
        <Metric label="Scheduled" value={data?.scheduled ?? 0} />
        <Metric label="Failed" value={data?.failed ?? 0} />
        <Metric label="Likes" value={data?.total_likes ?? 0} />
        <Metric label="Comments" value={data?.total_comments ?? 0} />
        <Metric label="Shares" value={data?.total_shares ?? 0} />
        <Metric label="Impressions" value={data?.total_impressions ?? 0} />
      </div>
    </section>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div className="card" style={{ background: '#0b1324' }}>
      <div className="muted" style={{ fontSize:12 }}>{label}</div>
      <div style={{ fontSize:22, fontWeight:700 }}>{value}</div>
    </div>
  );
}
