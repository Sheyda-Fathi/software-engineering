import Notes from "./Notes.jsx";
import { useState } from "react";
import AuthForm from "./AuthForm.jsx";

export default function App() {
  const [token, setToken] = useState(localStorage.getItem("token"));

  function login(newToken) {
    localStorage.setItem("token", newToken);
    setToken(newToken);
  }

  function logout() {
    localStorage.removeItem("token");
    setToken(null);
  }

  return (
    <main>
      <h1>Notes</h1>
          {token ? (
            <>
                <button onClick={logout}>Log out</button>
                <Notes token={token} />
            </>
            ) : (
                <AuthForm onLogin={login} />
            )}
    </main>
  );
}