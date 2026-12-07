import React, { useState } from 'react';

export default function CrudPanel() {
  const [token, setToken] = useState('');
  const [content, setContent] = useState('');
  const [result, setResult] = useState(null);
  const [busy, setBusy] = useState(false);

  async function submit(event) {
    event.preventDefault();
    if (busy || !token.trim() || !content.trim()) return;

    setBusy(true);
    setResult(null);

    try {
      const response = await fetch('/api/crud', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: 'Bearer ' + token.trim(),
        },
        body: JSON.stringify({ content }),
      });

      const body = await response.json().catch(() => null);
      setResult({ ok: response.status === 201, status: response.status, body });
      if (response.status === 201) setContent('');
    } catch {
      setResult({
        ok: false,
        status: null,
        body: { detail: 'Network connection failed' },
      });
    } finally {
      setBusy(false);
    }
  }

  return (
    <section style={{ marginTop: 32, borderTop: '1px solid #ddd', paddingTop: 16 }}>
      <h2>Supabase INSERT Test</h2>

      <form onSubmit={submit}>
        <p><label htmlFor="crud-token">CRUD API Token</label></p>
        <input
          id="crud-token"
          type="password"
          autoComplete="off"
          required
          value={token}
          onChange={(event) => setToken(event.target.value)}
          style={{ width: '100%', boxSizing: 'border-box', padding: 8 }}
        />

        <p><label htmlFor="crud-content">Content</label></p>
        <textarea
          id="crud-content"
          required
          maxLength={1000}
          rows={4}
          value={content}
          onChange={(event) => setContent(event.target.value)}
          style={{ width: '100%', boxSizing: 'border-box' }}
        />

        <p>
          <button type="submit" disabled={busy || !token.trim() || !content.trim()}>
            {busy ? 'Processing...' : 'INSERT'}
          </button>
        </p>
      </form>

      {result && (
        <section>
          <p role="status" style={{ color: result.ok ? '#14532d' : '#991b1b' }}>
            {result.ok ? 'INSERT PASS' : 'INSERT FAIL'}
            {' - '}
            {result.status ? `HTTP ${result.status}` : 'Network Error'}
          </p>
          <pre style={{ whiteSpace: 'pre-wrap', background: '#f5f5f5', padding: 12 }}>
            {JSON.stringify(result.body, null, 2)}
          </pre>
        </section>
      )}
    </section>
  );
}
