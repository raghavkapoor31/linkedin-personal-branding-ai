import './globals.css';
import Link from 'next/link';
import { Inter } from 'next/font/google';

const inter = Inter({ subsets: ['latin'], display: 'swap' });

export const metadata = { title: 'LPB', description: 'LinkedIn Personal Branding AI' };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <header className="navbar">
          <div className="container nav-inner">
            <div className="brand">LPB</div>
            <nav className="nav-links">
              <Link href="/">Home</Link>
              <Link href="/generate">Generate</Link>
              <Link href="/calendar">Calendar</Link>
              <Link href="/analytics">Analytics</Link>
              <a href="http://localhost:8000/api/auth/linkedin/login" target="_blank" rel="noreferrer" className="btn btn-secondary">Connect LinkedIn</a>
            </nav>
          </div>
        </header>
        <main className="container content-area">
          {children}
        </main>
        <footer className="footer">
          <div className="container">LinkedIn Personal Branding AI • Demo</div>
        </footer>
      </body>
    </html>
  );
}
