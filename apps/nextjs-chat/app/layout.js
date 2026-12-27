import './style.css';

export const metadata = { title: 'Chat with open models' };

export default function Layout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
