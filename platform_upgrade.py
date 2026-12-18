import sys
import pathlib

html_path = pathlib.Path(sys.argv[1])
app_type = sys.argv[2]
html = html_path.read_text(encoding="utf-8")

UPGRADE_BLOCK = f"""
<!-- 1095 WAVE 1 HIERARCHICAL STUDY PLATFORM & FULL-SCREEN READER -->
<style id="p1095-wave1-style">
  :root {{
    --p1095-font: 16px;
    --p1095-navy: #070d1d;
    --p1095-card: #0e1833;
    --p1095-border: rgba(224, 185, 88, 0.28);
    --p1095-gold: #e0b958;
    --p1095-gold-soft: #f4c95d;
    --p1095-text: #e2e8f0;
  }}
  html {{ scroll-behavior: smooth; }}
  header {{
    padding-top: max(16px, env(safe-area-inset-top)) !important;
  }}
  @media (max-width: 768px) {{
    header {{
      position: static !important;
      padding-bottom: 14px !important;
    }}
    header h1 {{
      font-size: 1.5rem !important;
      line-height: 1.22 !important;
    }}
    button, select, input, textarea, [role="button"] {{
      min-height: 44px;
    }}
  }}
  @media (max-width: 380px) {{
    header h1 {{ font-size: 1.35rem !important; }}
  }}

  /* Explorer & Filter Strip */
  #p1095-explorer-bar {{
    max-width: 960px;
    margin: 14px auto;
    padding: 14px;
    border-radius: 14px;
    background: var(--p1095-card);
    border: 1px solid var(--p1095-border);
    box-sizing: border-box;
  }}
  #p1095-explorer-title {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 10px;
  }}
  #p1095-explorer-title h2 {{
    margin: 0;
    font-size: 15px;
    color: var(--p1095-gold-soft);
    letter-spacing: 0.03em;
    text-transform: uppercase;
  }}
  #p1095-search-input {{
    width: 100%;
    padding: 10px 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: #081024;
    color: #f8fafc;
    font-size: 14px;
    box-sizing: border-box;
    margin-bottom: 10px;
  }}
  #p1095-filter-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 10px;
  }}
  .p1095-chip {{
    padding: 6px 12px;
    min-height: 36px !important;
    border-radius: 999px;
    border: 1px solid rgba(255, 255, 255, 0.18);
    background: #132145;
    color: #e2e8f0;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }}
  .p1095-chip.active {{
    background: var(--p1095-gold);
    color: #070d1d;
    border-color: var(--p1095-gold);
  }}
  #p1095-tree-container {{
    display: flex;
    flex-direction: column;
    gap: 8px;
    max-height: 440px;
    overflow-y: auto;
    padding-right: 2px;
  }}
  .p1095-tree-item {{
    padding: 11px 12px;
    border-radius: 10px;
    background: #091228;
    border: 1px solid rgba(255, 255, 255, 0.1);
    display: flex;
    flex-direction: column;
    gap: 4px;
    cursor: pointer;
    text-align: left;
  }}
  .p1095-tree-item:hover {{
    border-color: var(--p1095-gold);
  }}
  .p1095-tree-item-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }}
  .p1095-tree-item-title {{
    font-size: 14px;
    font-weight: 700;
    color: #f8fafc;
  }}
  .p1095-tree-item-sub {{
    font-size: 12px;
    color: #94a3b8;
  }}

  /* Provenance & Status Badges */
  .p1095-badge {{
    display: inline-block;
    padding: 3px 8px;
    border-radius: 6px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-right: 5px;
  }}
  .p1095-badge-official {{ background: rgba(16, 185, 129, 0.18); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.45); }}
  .p1095-badge-ref {{ background: rgba(224, 185, 88, 0.18); color: #f4c95d; border: 1px solid rgba(224, 185, 88, 0.45); }}
  .p1095-badge-pending {{ background: rgba(244, 63, 94, 0.18); color: #fda4af; border: 1px solid rgba(244, 63, 94, 0.45); }}
  .p1095-badge-done {{ background: rgba(56, 189, 248, 0.18); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.45); }}

  /* Full-Screen Dedicated Reader */
  #p1095-reader {{
    position: fixed;
    inset: 0;
    z-index: 10000;
    background: var(--p1095-navy);
    display: none;
    flex-direction: column;
    padding-top: max(12px, env(safe-area-inset-top));
    padding-bottom: max(12px, env(safe-area-inset-bottom));
  }}
  #p1095-reader-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 10px 14px;
    background: #0d1630;
    border-bottom: 1px solid var(--p1095-border);
  }}
  #p1095-reader-controls {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .p1095-rbtn {{
    padding: 6px 10px;
    min-height: 38px !important;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    background: #162347;
    color: #f8fafc;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
  }}
  .p1095-rbtn.active {{
    border-color: var(--p1095-gold);
    color: var(--p1095-gold-soft);
  }}
  #p1095-reader-scroll {{
    flex: 1;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    padding: 18px 16px 40px;
    color: var(--p1095-text);
    font-size: var(--p1095-font);
    line-height: 1.68;
  }}
  #p1095-reader-scroll h1, #p1095-reader-scroll h2, #p1095-reader-scroll h3 {{
    color: #ffffff;
    line-height: 1.3;
    margin: 0.75em 0 0.4em;
  }}
  #p1095-reader-scroll ul, #p1095-reader-scroll ol {{
    padding-left: 20px;
    margin: 10px 0;
  }}
  #p1095-reader-scroll li {{ margin-bottom: 8px; }}
  .p1095-section-card {{
    margin-top: 16px;
    padding: 14px;
    border-radius: 12px;
    background: #0f1a38;
    border: 1px solid rgba(255, 255, 255, 0.12);
  }}
  .p1095-section-card h4 {{
    margin: 0 0 8px 0;
    color: var(--p1095-gold-soft);
    font-size: 14px;
    text-transform: uppercase;
    letter-spacing: 0.03em;
  }}
  .p1095-safety-box {{
    margin-top: 14px;
    padding: 12px 14px;
    border-radius: 10px;
    background: rgba(244, 63, 94, 0.12);
    border: 1px solid rgba(244, 63, 94, 0.4);
    color: #fecdd3;
    font-size: 14px;
  }}
  #p1095-reader-note-input {{
    width: 100%;
    min-height: 84px;
    margin-top: 8px;
    padding: 10px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.22);
    background: #070d1d;
    color: #f8fafc;
    font-size: 14px;
    box-sizing: border-box;
  }}
  #p1095-reader-bottom {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    padding: 10px 14px;
    background: #0d1630;
    border-top: 1px solid rgba(255, 255, 255, 0.12);
  }}
  .p1095-primary-btn {{
    flex: 1;
    min-width: 130px;
    padding: 10px 12px;
    border-radius: 10px;
    border: none;
    background: var(--p1095-gold);
    color: #070d1d;
    font-weight: 700;
    font-size: 13px;
    cursor: pointer;
  }}
  #mobile-back-to-top {{
    position: fixed;
    right: 16px;
    bottom: 20px;
    z-index: 9990;
    padding: 10px 14px;
    border-radius: 999px;
    border: 1px solid rgba(224, 185, 88, 0.55);
    background: rgba(13, 22, 48, 0.95);
    color: #f8fafc;
    font-size: 13px;
    font-weight: 600;
    display: none;
  }}
</style>

<button id="mobile-back-to-top" type="button" aria-label="Scroll back to top">↑ Top</button>

<div id="p1095-reader" role="dialog" aria-modal="true" aria-label="Full-Screen Study Reader">
  <div id="p1095-reader-top">
    <button id="p1095-close-reader" class="p1095-rbtn" type="button" aria-label="Back to contents">← Contents</button>
    <div id="p1095-reader-controls">
      <button id="p1095-font-dec" class="p1095-rbtn" type="button" aria-label="Decrease font size">A-</button>
      <button id="p1095-font-inc" class="p1095-rbtn" type="button" aria-label="Increase font size">A+</button>
      <button id="p1095-bookmark-btn" class="p1095-rbtn" type="button" aria-label="Bookmark item">☆ Save</button>
    </div>
  </div>
  <div id="p1095-reader-scroll">
    <div id="p1095-provenance-bar"></div>
    <div id="p1095-reader-content"></div>

    <div id="p1095-exercise-box" class="p1095-section-card">
      <h4>Optional Practice Exercise &amp; Application Check (No Locks)</h4>
      <p id="p1095-exercise-prompt" style="margin:0 0 8px 0;font-size:14px;color:#cbd5e1;">
        Optional reflection: Summarize one key principle from this lesson and how you will apply it in your next session.
      </p>
      <label style="display:flex;align-items:center;gap:8px;font-size:13px;color:#e2e8f0;cursor:pointer;">
        <input id="p1095-exercise-check" type="checkbox" style="width:18px;height:18px;min-height:18px;" />
        Mark optional exercise attempted (informational only — never gates progression)
      </label>
    </div>

    <div class="p1095-section-card">
      <h4>Personal Study Notes (Stored Locally)</h4>
      <textarea id="p1095-reader-note-input" placeholder="Record notes, calculations, cues, or follow-up questions..."></textarea>
    </div>
  </div>
  <div id="p1095-reader-bottom">
    <button id="p1095-prev-btn" class="p1095-rbtn" type="button" aria-label="Previous item">‹ Prev</button>
    <button id="p1095-next-btn" class="p1095-rbtn" type="button" aria-label="Next item">Next ›</button>
    <button id="p1095-done-btn" class="p1095-rbtn" type="button" aria-label="Mark reading complete">✓ Done Reading</button>
    <button id="p1095-review-btn" class="p1095-primary-btn" type="button" aria-label="Close reader and move to review">Move to Review →</button>
  </div>
</div>

<script id="p1095-wave1-script">
document.addEventListener("DOMContentLoaded", function () {{
  var APP_TYPE = "{app_type}";
  var STORAGE_KEY = "p1095_study_platform_v1_" + APP_TYPE;
  var state = {{
    version: 1,
    bookmarks: {{}},
    read: {{}},
    exercises: {{}},
    notes: {{}},
    fontSize: 16
  }};
  try {{
    var raw = localStorage.getItem(STORAGE_KEY);
    if (raw) state = Object.assign(state, JSON.parse(raw));
  }} catch (e) {{}}

  function saveState() {{
    try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }} catch (e) {{}}
  }}

  document.documentElement.style.setProperty("--p1095-font", (state.fontSize || 16) + "px");

  document.querySelectorAll("input, textarea, select, button").forEach(function (el, idx) {{
    if (!el.getAttribute("aria-label")) {{
      var lbl = el.placeholder || el.textContent.trim() || el.id || ("control-" + idx);
      if (lbl) el.setAttribute("aria-label", lbl.slice(0, 80));
    }}
  }});

  // Inject Hierarchical Study Explorer right after header
  var header = document.querySelector("header");
  var explorer = document.createElement("section");
  explorer.id = "p1095-explorer-bar";
  explorer.setAttribute("aria-label", "Hierarchical Curriculum Explorer");
  explorer.innerHTML = [
    '<div id="p1095-explorer-title">',
      '<h2>Study Explorer · Open Access (Zero Locks)</h2>',
      '<span id="p1095-progress-pill" style="font-size:12px;color:#f4c95d;font-weight:700;">0 Read</span>',
    '</div>',
    '<input id="p1095-search-input" type="search" placeholder="Search academies, modules, topics, or lessons..." aria-label="Search curriculum" />',
    '<div id="p1095-filter-row">',
      '<button type="button" class="p1095-chip active" data-filter="all">All Items</button>',
      '<button type="button" class="p1095-chip" data-filter="saved">★ Saved</button>',
      '<button type="button" class="p1095-chip" data-filter="unread">Unread</button>',
      '<button type="button" class="p1095-chip" data-filter="done">✓ Read</button>',
    '</div>',
    '<div id="p1095-tree-container"></div>'
  ].join("");

  if (header && header.parentNode) {{
    header.parentNode.insertBefore(explorer, header.nextSibling);
  }} else {{
    document.body.insertBefore(explorer, document.body.firstChild);
  }}

  var reader = document.getElementById("p1095-reader");
  var readerScroll = document.getElementById("p1095-reader-scroll");
  var readerContent = document.getElementById("p1095-reader-content");
  var provBar = document.getElementById("p1095-provenance-bar");
  var noteInput = document.getElementById("p1095-reader-note-input");
  var exCheck = document.getElementById("p1095-exercise-check");
  var exPrompt = document.getElementById("p1095-exercise-prompt");
  var bookmarkBtn = document.getElementById("p1095-bookmark-btn");
  var doneBtn = document.getElementById("p1095-done-btn");
  var treeContainer = document.getElementById("p1095-tree-container");
  var searchInput = document.getElementById("p1095-search-input");
  var progressPill = document.getElementById("p1095-progress-pill");

  var catalog = [];
  var currentFilter = "all";
  var currentIdx = -1;

  function esc(str) {{
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }}

  function formatLessonHTML(item) {{
    if (item.html) return item.html;
    var parts = ['<h2>' + esc(item.title) + '</h2>'];
    if (item.academy) {{
      parts.push('<p style="color:#f4c95d;font-size:13px;font-weight:700;margin-top:0;">' + esc(item.academy) + (item.module ? ' · ' + esc(item.module) : '') + '</p>');
    }}
    if (item.objectives && item.objectives.length) {{
      parts.push('<div class="p1095-section-card"><h4>Learning Objectives</h4><ul>' + item.objectives.map(function (o) {{ return '<li>' + esc(o) + '</li>'; }}).join('') + '</ul></div>');
    }}
    if (item.sections && item.sections.length) {{
      item.sections.forEach(function (sec) {{
        var heading = sec.heading || sec.title || "Teaching Section";
        var body = sec.content || sec.body || sec.text || "";
        parts.push('<div class="p1095-section-card"><h4>' + esc(heading) + '</h4><p style="margin:0;white-space:pre-line;">' + esc(body) + '</p></div>');
      }});
    }} else if (item.body) {{
      parts.push('<div class="p1095-section-card"><h4>Lesson Content</h4><p style="margin:0;white-space:pre-line;">' + esc(item.body) + '</p></div>');
    }}
    if (item.key_terms && item.key_terms.length) {{
      parts.push('<div class="p1095-section-card"><h4>Key Terms</h4><ul>' + item.key_terms.map(function (k) {{ return '<li>' + esc(typeof k === "string" ? k : (k.term + ": " + k.definition)) + '</li>'; }}).join('') + '</ul></div>');
    }}
    if (item.recap) {{
      parts.push('<div class="p1095-section-card"><h4>Recap</h4><p style="margin:0;">' + esc(item.recap) + '</p></div>');
    }}
    if (item.safety_notes || APP_TYPE === "human_performance") {{
      var safetyTxt = item.safety_notes || "Supervised coaching & safety boundary: Progress gradually, stop immediately on sharp pain or dizziness, and practice partner/sparring/submission drills only under qualified supervision.";
      parts.push('<div class="p1095-safety-box"><strong>Safety &amp; Coaching Guidance:</strong> ' + esc(safetyTxt) + '</div>');
    }}
    return parts.join("");
  }}

  function openReaderAt(idx) {{
    if (idx < 0 || idx >= catalog.length) return;
    currentIdx = idx;
    var item = catalog[idx];
    var badges = "";
    if (item.provenance === "official") {{
      badges += '<span class="p1095-badge p1095-badge-official">Official Curriculum</span>';
    }} else {{
      badges += '<span class="p1095-badge p1095-badge-ref">Reference Study Material</span>';
    }}
    if (item.pending) {{
      badges += '<span class="p1095-badge p1095-badge-pending">Pending LMS Verification</span>';
    }}
    provBar.innerHTML = badges;
    readerContent.innerHTML = formatLessonHTML(item);
    exPrompt.textContent = item.exercise || ("Optional exercise for " + item.title + ": Apply the core concept in a 10-minute practical drill or calculation and note your result below.");
    syncReaderState();
    readerScroll.scrollTop = 0;
    reader.style.display = "flex";
    document.body.style.overflow = "hidden";
  }}

  function syncReaderState() {{
    if (currentIdx < 0 || !catalog[currentIdx]) return;
    var id = catalog[currentIdx].id;
    var bm = !!state.bookmarks[id];
    bookmarkBtn.textContent = bm ? "★ Saved" : "☆ Save";
    bookmarkBtn.classList.toggle("active", bm);

    var rd = !!state.read[id];
    doneBtn.textContent = rd ? "✓ Read Recorded" : "✓ Done Reading";
    doneBtn.classList.toggle("active", rd);

    exCheck.checked = !!state.exercises[id];
    noteInput.value = state.notes[id] || "";
    updateProgressPill();
  }}

  function updateProgressPill() {{
    var readCount = Object.keys(state.read).filter(function (k) {{ return state.read[k]; }}).length;
    progressPill.textContent = readCount + " / " + catalog.length + " Read";
  }}

  function renderTree() {{
    var q = (searchInput.value || "").toLowerCase().trim();
    treeContainer.innerHTML = "";
    var shown = 0;
    catalog.forEach(function (item, idx) {{
      var isBm = !!state.bookmarks[item.id];
      var isRd = !!state.read[item.id];
      if (currentFilter === "saved" && !isBm) return;
      if (currentFilter === "unread" && isRd) return;
      if (currentFilter === "done" && !isRd) return;
      var hay = (item.title + " " + (item.academy || "") + " " + (item.module || "") + " " + (item.searchText || "")).toLowerCase();
      if (q && hay.indexOf(q) === -1) return;

      shown++;
      var row = document.createElement("button");
      row.type = "button";
      row.className = "p1095-tree-item";
      var badgeHtml = item.provenance === "official"
        ? '<span class="p1095-badge p1095-badge-official">Official</span>'
        : '<span class="p1095-badge p1095-badge-ref">Reference</span>';
      if (item.pending) badgeHtml += '<span class="p1095-badge p1095-badge-pending">Pending LMS</span>';
      if (isRd) badgeHtml += '<span class="p1095-badge p1095-badge-done">✓ Read</span>';
      if (isBm) badgeHtml += '<span class="p1095-badge p1095-badge-ref">★</span>';

      row.innerHTML =
        '<div class="p1095-tree-item-top"><span class="p1095-tree-item-title">' + esc(item.title) + '</span><span>' + badgeHtml + '</span></div>' +
        '<div class="p1095-tree-item-sub">' + esc(item.academy || "Programme Module") + (item.module ? " · " + esc(item.module) : "") + '</div>';
      row.addEventListener("click", function () {{ openReaderAt(idx); }});
      treeContainer.appendChild(row);
    }});

    if (shown === 0) {{
      treeContainer.innerHTML = '<div style="padding:14px;color:#94a3b8;font-size:13px;">No matching items found. Clear search or switch filter chip above.</div>';
    }}
    updateProgressPill();
  }}

  searchInput.addEventListener("input", renderTree);
  document.querySelectorAll(".p1095-chip").forEach(function (chip) {{
    chip.addEventListener("click", function () {{
      document.querySelectorAll(".p1095-chip").forEach(function (c) {{ c.classList.remove("active"); }});
      chip.classList.add("active");
      currentFilter = chip.getAttribute("data-filter");
      renderTree();
    }});
  }});

  bookmarkBtn.addEventListener("click", function () {{
    if (currentIdx < 0) return;
    var id = catalog[currentIdx].id;
    state.bookmarks[id] = !state.bookmarks[id];
    saveState();
    syncReaderState();
    renderTree();
  }});

  doneBtn.addEventListener("click", function () {{
    if (currentIdx < 0) return;
    var id = catalog[currentIdx].id;
    state.read[id] = !state.read[id];
    saveState();
    syncReaderState();
    renderTree();
  }});

  exCheck.addEventListener("change", function () {{
    if (currentIdx < 0) return;
    var id = catalog[currentIdx].id;
    state.exercises[id] = exCheck.checked;
    saveState();
  }});

  noteInput.addEventListener("input", function () {{
    if (currentIdx < 0) return;
    var id = catalog[currentIdx].id;
    state.notes[id] = noteInput.value;
    saveState();
  }});

  document.getElementById("p1095-font-dec").addEventListener("click", function () {{
    state.fontSize = Math.max(13, (state.fontSize || 16) - 1);
    document.documentElement.style.setProperty("--p1095-font", state.fontSize + "px");
    saveState();
  }});
  document.getElementById("p1095-font-inc").addEventListener("click", function () {{
    state.fontSize = Math.min(22, (state.fontSize || 16) + 1);
    document.documentElement.style.setProperty("--p1095-font", state.fontSize + "px");
    saveState();
  }});

  function closeReader(goReview) {{
    reader.style.display = "none";
    document.body.style.overflow = "";
    if (goReview) {{
      var rev = document.querySelector("textarea:not(#p1095-reader-note-input), #reviewInput, [id*='review' i]");
      if (rev) rev.scrollIntoView({{ behavior: "smooth", block: "center" }});
    }}
  }}
  document.getElementById("p1095-close-reader").addEventListener("click", function () {{ closeReader(false); }});
  document.getElementById("p1095-review-btn").addEventListener("click", function () {{ closeReader(true); }});
  document.getElementById("p1095-prev-btn").addEventListener("click", function () {{
    if (currentIdx > 0) openReaderAt(currentIdx - 1);
  }});
  document.getElementById("p1095-next-btn").addEventListener("click", function () {{
    if (currentIdx + 1 < catalog.length) openReaderAt(currentIdx + 1);
  }});

  function buildCatalogFromDOM() {{
    var domItems = Array.from(document.querySelectorAll("main button, main li, .academy-item, .lesson-item, .module-item")).filter(function (el) {{
      if (el.closest("#p1095-explorer-bar, #p1095-reader, header, footer, form")) return false;
      var t = (el.innerText || "").trim();
      if (!t || t.length < 4 || t.length > 180) return false;
      var low = t.toLowerCase();
      if (low.includes("save") || low.includes("export") || low.includes("import") || low.includes("reset")) return false;
      return true;
    }});
    domItems.forEach(function (el, i) {{
      var title = (el.innerText || "").split("\\n")[0].trim();
      var low = title.toLowerCase();
      catalog.push({{
        id: APP_TYPE + "_item_" + i,
        title: title,
        academy: APP_TYPE === "leadership" ? "1095 Leadership Architecture" : "1095 Human Performance",
        provenance: (APP_TYPE === "leadership" && (low.includes("smu") || low.includes("bba"))) ? "official" : "reference",
        pending: low.includes("pending"),
        body: (el.innerText || title) + "\\n\\nNote: Select any module or lesson from the Study Explorer to read in full-screen mode, attach notes, and record progress without locks.",
        searchText: el.innerText || title
      }});
    }});
    renderTree();
  }}

  if (APP_TYPE === "human_performance") {{
    fetch("./content/human_performance_curriculum.json")
      .then(function (r) {{ return r.ok ? r.json() : Promise.reject(); }})
      .then(function (data) {{
        var academies = data.academies || data;
        if (Array.isArray(academies)) {{
          academies.forEach(function (ac, aIdx) {{
            var acTitle = ac.title || ac.name || ("Academy " + (aIdx + 1));
            var lessons = ac.lessons || [];
            lessons.forEach(function (ls, lIdx) {{
              catalog.push({{
                id: ls.id || ("hp_" + aIdx + "_" + lIdx),
                title: ls.title || ("Lesson " + (lIdx + 1)),
                academy: acTitle,
                module: ls.module || ls.level || ("Lesson " + (lIdx + 1) + " of 10"),
                provenance: "reference",
                pending: false,
                objectives: ls.objectives || ls.learning_objectives || [],
                sections: ls.sections || [],
                body: ls.content || ls.summary || ls.overview || "",
                key_terms: ls.key_terms || [],
                recap: ls.recap || "",
                safety_notes: ls.safety_notes || ls.safety || "",
                exercise: ls.exercise || ls.practical_drill || "",
                searchText: JSON.stringify(ls)
              }});
            }});
          }});
        }}
        if (catalog.length > 0) {{
          renderTree();
        }} else {{
          buildCatalogFromDOM();
        }}
      }})
      .catch(function () {{ buildCatalogFromDOM(); }});
  }} else {{
    buildCatalogFromDOM();
  }}

  var topBtn = document.getElementById("mobile-back-to-top");
  if (topBtn) {{
    window.addEventListener("scroll", function () {{
      topBtn.style.display = window.scrollY > 360 ? "inline-flex" : "none";
    }}, {{ passive: true }});
    topBtn.addEventListener("click", function () {{
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }});
  }}

  // Android WebView Safe Export Helper
  var origCreateElement = document.createElement.bind(document);
  document.createElement = function (tag) {{
    var el = origCreateElement(tag);
    if (String(tag).toLowerCase() === "a") {{
      var origClick = el.click.bind(el);
      el.click = function () {{
        if (el.hasAttribute("download") && el.href && el.href.startsWith("blob:")) {{
          fetch(el.href).then(function (r) {{ return r.text(); }}).then(function (txt) {{
            var fname = el.getAttribute("download") || "1095-backup.json";
            if (navigator.share && navigator.canShare) {{
              var file = new File([txt], fname, {{ type: "application/json" }});
              if (navigator.canShare({{ files: [file] }})) {{
                navigator.share({{ files: [file], title: fname }}).catch(function () {{}});
                return;
              }}
            }}
            if (navigator.clipboard && navigator.clipboard.writeText) {{
              navigator.clipboard.writeText(txt).then(function () {{
                alert("Backup JSON copied to clipboard (" + fname + "). Paste into a file or notes app to save safely.");
              }}).catch(function () {{ origClick(); }});
            }} else {{
              origClick();
            }}
          }}).catch(function () {{ origClick(); }});
          return;
        }}
        origClick();
      }};
    }}
    return el;
  }};
}});
</script>
"""

if "p1095-wave1-style" not in html and "</body>" in html:
    html = html.replace("</body>", UPGRADE_BLOCK + "\n</body>")
    html_path.write_text(html, encoding="utf-8")
    print("Applied Wave 1 Study Platform Upgrade to:", html_path)
