export default function Home() {
  return (
    <main style={{ padding: 24, fontFamily: 'Inter, system-ui, Avenir' }}>
      <h1>LinkedIn Personal Branding AI</h1>
      <p>Connect your LinkedIn and start generating content.</p>
      <div style={{ display: 'flex', gap: 12, marginTop: 16 }}>
        <a href="http://localhost:8000/api/auth/linkedin/login" target="_blank" rel="noreferrer">Connect LinkedIn</a>
        <a href="/generate" style={{ textDecoration: 'none' }}>Generate Content</a>
        <a href="/calendar" style={{ textDecoration: 'none' }}>Calendar</a>
        <a href="/analytics" style={{ textDecoration: 'none' }}>Analytics</a>
      </div>
    </main>
  );
}
