import useSWR from "swr";

const fetcher = (url: string) => fetch(url).then(res => res.json());

export default function AnalyticsPage() {
  const { data } = useSWR("http://localhost:8000/api/analytics/summary", fetcher, { refreshInterval: 8000 });

  return (
    <main style={{ padding: 24 }}>
      <h2>Analytics</h2>
      {data ? (
        <div style={{ display: 'grid', gap: 8 }}>
          <div>Total posts: {data.total_posts}</div>
          <div>Posted: {data.posted}</div>
          <div>Scheduled: {data.scheduled}</div>
          <div>Failed: {data.failed}</div>
          <div>Likes: {data.total_likes}</div>
          <div>Comments: {data.total_comments}</div>
          <div>Shares: {data.total_shares}</div>
          <div>Impressions: {data.total_impressions}</div>
        </div>
      ) : (
        <div>Loading…</div>
      )}
    </main>
  );
}
