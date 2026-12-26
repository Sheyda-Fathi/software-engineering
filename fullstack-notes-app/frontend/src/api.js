const API_URL = "http://127.0.0.1:8000";

export async function api(path, { method = "GET", token, json, form } = {}) {
  const headers = {};
  if (token) headers.Authorization = `Bearer ${token}`;
  if (json) headers["Content-Type"] = "application/json";
  const body = json ? JSON.stringify(json) : form ? new URLSearchParams(form) : undefined;

  const response = await fetch(API_URL + path, { method, headers, body });
  if (response.status === 204) return null;
  const data = await response.json();
  if (!response.ok) {
    const error = new Error(typeof data.detail === "string" ? data.detail : "Check your input");
    error.status = response.status;
    throw error;
  }
  return data;
}