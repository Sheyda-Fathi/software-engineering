import { useState } from "react";
import { api } from "./api.js";

export default function AuthForm({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  async function send(isNew) {
    setError("");
    try {
      if (isNew) await api("/register", { method: "POST", json: { username, password } });
      const data = await api("/login", { method: "POST", form: { username, password } });
      onLogin(data.access_token);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <form onSubmit={(e) => { e.preventDefault(); send(false); }}>
      <label htmlFor="username">Username</label>
      <input id="username" value={username} onChange={(e) => setUsername(e.target.value)} />
      <label htmlFor="password">Password (8+ characters)</label>
      <input id="password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      <p role="alert">{error}</p>
      <button>Log in</button>
      <button type="button" onClick={() => send(true)}>Register</button>
    </form>
  );
}