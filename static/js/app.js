const memories = [
  {
    id: 1,
    place_name: "The old corner shop",
    location: "Brighton, UK",
    note: "The bell above the door still rings the same way, and the smell of tea and dust stays in my memory.",
    memory_date: "Spring 2019",
    image_filename: "https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=900&q=80"
  },
  {
    id: 2,
    place_name: "River path at dusk",
    location: "Portland, Oregon",
    note: "The water kept catching the last light, and the whole walk felt quieter than the city behind it.",
    memory_date: "Autumn 2021",
    image_filename: "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80"
  },
  {
    id: 3,
    place_name: "The rooftop garden",
    location: "Lisbon, Portugal",
    note: "A hundred tiny lights and a view over the tiles made it feel like the city had turned into a story.",
    memory_date: "Summer 2023",
    image_filename: "https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=900&q=80"
  }
];

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/\"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function getQuery() {
  return new URLSearchParams(window.location.search).get("q") || "";
}

function getMemoryId() {
  return Number(new URLSearchParams(window.location.search).get("id") || 0);
}

function renderHome() {
  const searchInput = document.getElementById("searchInput");
  const feed = document.getElementById("feed");
  if (!feed || !searchInput) return;

  const query = getQuery().toLowerCase().trim();
  const filtered = memories.filter((memory) => {
    const haystack = `${memory.place_name} ${memory.location} ${memory.note}`.toLowerCase();
    return haystack.includes(query);
  });

  if (!filtered.length) {
    feed.innerHTML = `
      <div class="empty-state">
        <p>No memories match that search yet.</p>
      </div>
    `;
    return;
  }

  feed.innerHTML = `
    <div class="feed">
      ${filtered.map((memory) => `
        <a class="card" href="./detail.html?id=${memory.id}">
          <div class="card-media">
            <img src="${memory.image_filename}" alt="${escapeHtml(memory.place_name)}">
            <span class="catalog-no">No. ${String(memory.id).padStart(3, "0")}</span>
          </div>
          <div class="card-body">
            <h2>${escapeHtml(memory.place_name)}</h2>
            <p class="card-location">${escapeHtml(memory.location)}</p>
            <p class="card-note">${escapeHtml(memory.note.slice(0, 110))}${memory.note.length > 110 ? "…" : ""}</p>
            <p class="card-date">${escapeHtml(memory.memory_date)}</p>
          </div>
        </a>
      `).join("")}
    </div>
  `;
}

function renderDetail() {
  const detailView = document.getElementById("detailView");
  if (!detailView) return;

  const memory = memories.find((item) => item.id === getMemoryId());
  if (!memory) {
    detailView.innerHTML = `
      <div class="empty-state">
        <p>This memory could not be found.</p>
        <a class="btn-upload" href="./index.html">Back to the archive</a>
      </div>
    `;
    return;
  }

  detailView.innerHTML = `
    <section class="detail">
      <a class="back-link" href="./index.html">← Back to the archive</a>
      <div class="detail-grid">
        <div class="detail-media">
          <img src="${memory.image_filename}" alt="${escapeHtml(memory.place_name)}">
        </div>
        <div class="detail-body">
          <span class="catalog-no standalone">No. ${String(memory.id).padStart(3, "0")}</span>
          <h1>${escapeHtml(memory.place_name)}</h1>
          <p class="detail-location">${escapeHtml(memory.location)}</p>
          <p class="detail-date">${escapeHtml(memory.memory_date)}</p>
          <p class="detail-note">${escapeHtml(memory.note)}</p>
        </div>
      </div>
    </section>
  `;
}

function init() {
  const searchInput = document.getElementById("searchInput");
  if (searchInput) {
    searchInput.value = getQuery();
    searchInput.addEventListener("input", renderHome);
  }

  if (document.getElementById("feed")) {
    renderHome();
  }

  if (document.getElementById("detailView")) {
    renderDetail();
  }
}

document.addEventListener("DOMContentLoaded", init);
