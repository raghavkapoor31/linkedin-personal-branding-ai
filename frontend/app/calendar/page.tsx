"use client";
import useSWR from "swr";

const fetcher = (url: string) => fetch(url).then(res => res.json());

export default function CalendarPage() {
  const { data, error } = useSWR("/backend/api/calendar/scheduled", fetcher, { refreshInterval: 5000 });

  if (error) return <section className="stack gap-lg"><h2>Calendar</h2><div className="card">Error loading calendar.</div></section>;

  return (
    <section className="stack gap-lg">
      <h2>Content Calendar</h2>
      <div className="card">
        {!data?.length ? (
          <div className="muted">No scheduled items yet.</div>
        ) : (
          <ul className="stack gap-sm" style={{ listStyle: 'none', padding: 0 }}>
            {data.map((item: any) => (
              <li key={item.id} className="row" style={{ justifyContent:'space-between', borderBottom: '1px solid #1f2937', padding: '10px 0' }}>
                <span>Content {item.content_id}</span>
                <span>{new Date(item.scheduled_for).toLocaleString()}</span>
                <span className="muted">{item.status}</span>
              </li>
            ))}
          </ul>
        )}
      </div>
    </section>
  );
}
