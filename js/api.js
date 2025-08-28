// api.js

// Default API base
let API_BASE = localStorage.getItem("apiBase") || "http://localhost:8000";

// Save API base when user clicks "Save"
document.addEventListener("DOMContentLoaded", () => {
  const input = document.getElementById("apiBase");
  const saveBtn = document.getElementById("saveApi");

  if (input) {
    input.value = API_BASE;
  }

  if (saveBtn) {
    saveBtn.addEventListener("click", () => {
      const newBase = input.value.trim();
      if (newBase) {
        API_BASE = newBase;
        localStorage.setItem("apiBase", API_BASE);
        alert(`API base URL saved: ${API_BASE}`);
      }
    });
  }
});

// Wrapper for GET requests
async function apiGet(endpoint) {
  try {
    const res = await fetch(`${API_BASE}${endpoint}`);
    if (!res.ok) throw new Error("Request failed: " + res.status);
    return await res.json();
  } catch (err) {
    console.error("API GET error:", err);
    alert("Error fetching data from server.");
    return null;
  }
}

// Wrapper for POST requests
async function apiPost(endpoint, data) {
  try {
    const res = await fetch(`${API_BASE}${endpoint}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error("Request failed: " + res.status);
    return await res.json();
  } catch (err) {
    console.error("API POST error:", err);
    alert("Error sending data to server.");
    return null;
  }
}
