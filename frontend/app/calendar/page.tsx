import useSWR from "swr";

const fetcher = (url: string) => fetch(url).then(res => res.json());

export default function CalendarPage() {
  const { data } = useSWR("http://localhost:8000/api/calendar/scheduled", fetcher, { refreshInterval: 5000 });

  return (
    <main style={{ padding: 24 }}>
      <h2>Content Calendar</h2>
      <ul>
        {(data || []).map((item: any) => (
          <li key={item.id}>
            Content {item.content_id} → {new Date(item.scheduled_for).toLocaleString()} ({item.status})
          </li>
        ))}
      </ul>
    </main>
  );
}
