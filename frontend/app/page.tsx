export default function Home() {
  return (
    <section className="stack gap-lg">
      <h1>LinkedIn Personal Branding AI</h1>
      <p className="muted">Research trends, generate brand-consistent posts, schedule, and track engagement.</p>
      <div className="row gap-sm">
        <a className="btn" href="/generate">Generate Content</a>
        <a className="btn" href="/calendar">Calendar</a>
        <a className="btn" href="/analytics">Analytics</a>
        <a className="btn btn-secondary" href="http://localhost:8000/api/auth/linkedin/login" target="_blank" rel="noreferrer">Connect LinkedIn</a>
      </div>
      <div className="card">
        <h3>How it works</h3>
        <ol>
          <li>Connect your LinkedIn (optional for demo).</li>
          <li>Generate content tailored to your role and voice.</li>
          <li>Schedule posts and monitor performance.</li>
        </ol>
      </div>
    </section>
  );
}
