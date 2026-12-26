import { useEffect, useState } from "react";
import { api } from "./api.js";

const empty = { title: "", content: "" };

export default function Notes({ token }) {
  const [notes, setNotes] = useState([]);
  const [draft, setDraft] = useState(empty);
  const [editingId, setEditingId] = useState(null);
  const [error, setError] = useState("");

  async function run(action) {
    setError("");
    try {
      await action();
      setNotes(await api("/notes", { token }));
    } catch (err) {
      setError(err.message);
    }
  }

  useEffect(() => {
    api("/notes", { token })
      .then(setNotes)
      .catch((err) => setError(err.message));
  }, [token]);

  function reset() {
    setDraft(empty);
    setEditingId(null);
  }

  function save(event) {
    event.preventDefault();
    run(async () => {
      const path = editingId ? `/notes/${editingId}` : "/notes";
      await api(path, { method: editingId ? "PUT" : "POST", token, json: draft });
      reset();
    });
  }

  function edit(note) {
    setEditingId(note.id);
    setDraft({ title: note.title, content: note.content });
  }

  function remove(id) {
    run(async () => {
      await api(`/notes/${id}`, { method: "DELETE", token });
      if (id === editingId) reset();
    });
  }

  return (
    <>
      <form onSubmit={save}>
        <label htmlFor="title">Title</label>
        <input id="title" required value={draft.title}
          onChange={(e) => setDraft({ ...draft, title: e.target.value })} />
        <label htmlFor="content">Content</label>
        <textarea id="content" value={draft.content}
          onChange={(e) => setDraft({ ...draft, content: e.target.value })} />
        <button>{editingId ? "Save" : "Add"}</button>
        {editingId && <button type="button" onClick={reset}>Cancel</button>}
      </form>
      <p role="alert">{error}</p>
      {notes.map((note) => (
        <article key={note.id}>
          <h3>{note.title}</h3>
          <p>{note.content}</p>
          <button onClick={() => edit(note)}>Edit</button>
          <button onClick={() => remove(note.id)}>Delete</button>
        </article>
      ))}
    </>
  );
}