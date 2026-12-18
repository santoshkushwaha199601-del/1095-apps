import sys, pathlib, json

html_path = pathlib.Path(sys.argv[1])
app_type = sys.argv[2]
html = html_path.read_text(encoding="utf-8")

pack_json = "{}"
if app_type == "leadership":
    cand = pathlib.Path("www/content/leadership_wave2_wave3.json")
    if cand.exists():
        pack_json = cand.read_text(encoding="utf-8")

platform_patch = f"""
<style id="p1095-wave3-style">
  :root {{ --reader-font-size: 16px; }}
  html {{ scroll-behavior: smooth; }}
  header {{ padding-top: max(16px, env(safe-area-inset-top)) !important; }}
  @media (max-width: 768px) {{
    header, nav, [role="tablist"], .tabs, .tab-bar {{
      position: static !important;
      top: auto !important;
    }}
    header {{ padding-bottom: 14px !important; }}
    header h1 {{ font-size: 1.55rem !important; line-height: 1.22 !important; }}
    button, select, input, textarea, [role="button"] {{ min-height: 44px; }}
  }}
  #p1095-explorer {{
    margin: 14px auto;
    max-width: 960px;
    padding: 14px;
    border-radius: 14px;
    background: #0d1630;
    border: 1px solid rgba(224, 185, 88, 0.35);
    color: #f8fafc;
  }}
  #p1095-search-input {{
    width: 100%;
    padding: 10px 12px;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.2);
    background: #070d1d;
    color: #fff;
    font-size: 15px;
    box-sizing: border-box;
    margin-bottom: 10px;
  }}
  .p1095-filter-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 12px;
  }}
  .p1095-chip {{
    padding: 6px 12px;
    min-height: 36px !important;
    border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.2);
    background: #142144;
    color: #e2e8f0;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }}
  .p1095-chip.active {{
    background: #e0b958;
    color: #0b132b;
    border-color: #e0b958;
  }}
  .p1095-tree-card {{
    padding: 12px;
    border-radius: 10px;
    background: #101c3d;
    border: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 8px;
    cursor: pointer;
  }}
  .p1095-tree-card:hover {{ border-color: #e0b958; }}
  .p1095-badge {{
    display: inline-block;
    padding: 2px 7px;
    border-radius: 5px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-right: 6px;
    margin-bottom: 4px;
  }}
  .p1095-badge-official {{ background: rgba(16,185,129,0.18); color: #6ee7b7; border: 1px solid rgba(16,185,129,0.45); }}
  .p1095-badge-ref {{ background: rgba(224,185,88,0.18); color: #f4c95d; border: 1px solid rgba(224,185,88,0.45); }}
  .p1095-badge-pending {{ background: rgba(244,63,94,0.18); color: #fda4af; border: 1px solid rgba(244,63,94,0.45); }}

  #p1095-reader {{
    position: fixed;
    inset: 0;
    z-index: 10000;
    background: #070d1d;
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
    border-bottom: 1px solid rgba(224, 185, 88, 0.3);
  }}
  .p1095-rbtn {{
    padding: 6px 10px;
    min-height: 38px !important;
    border-radius: 8px;
    border: 1px solid rgba(255,255,255,0.2);
    background: #162347;
    color: #f8fafc;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
  }}
  .p1095-rbtn.active {{ border-color: #e0b958; color: #f4c95d; }}
  #p1095-reader-scroll {{
    flex: 1;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    padding: 18px 16px 40px;
    color: #e2e8f0;
    font-size: var(--reader-font-size);
    line-height: 1.68;
  }}
  .p1095-section-box {{
    margin: 14px 0;
    padding: 14px;
    border-radius: 10px;
    background: #0e1836;
    border: 1px solid rgba(255,255,255,0.1);
  }}
  .p1095-formula-box {{
    margin: 12px 0;
    padding: 12px;
    border-radius: 10px;
    background: #091229;
    border-left: 4px solid #38bdf8;
  }}
  .p1095-formula-expr {{
    font-family: monospace;
    font-size: 1.05em;
    color: #7dd3fc;
    font-weight: 700;
    margin: 6px 0;
  }}
  #p1095-reader-note-input {{
    width: 100%;
    min-height: 84px;
    margin-top: 8px;
    padding: 10px;
    border-radius: 8px;
    border: 1px solid rgba(255,255,255,0.2);
    background: #070d1d;
    color: #fff;
    font-size: 14px;
    box-sizing: border-box;
  }}
  #p1095-reader-bottom {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    padding: 10px 14px;
    background: #0d1630;
    border-top: 1px solid rgba(255,255,255,0.12);
  }}
  .p1095-primary-btn {{
    flex: 1;
    min-width: 130px;
    padding: 10px 12px;
    border-radius: 10px;
    border: none;
    background: #e0b958;
    color: #0b132b;
    font-weight: 700;
    font-size: 13px;
    cursor: pointer;
  }}
</style>

<div id="p1095-reader" role="dialog" aria-modal="true" aria-label="Full-Screen Lesson Reader">
  <div id="p1095-reader-top">
    <button id="p1095-close-reader" class="p1095-rbtn" type="button" aria-label="Back to contents">← Contents</button>
    <div style="display:flex;gap:6px;">
      <button id="p1095-font-dec" class="p1095-rbtn" type="button" aria-label="Decrease font size">A-</button>
      <button id="p1095-font-inc" class="p1095-rbtn" type="button" aria-label="Increase font size">A+</button>
      <button id="p1095-bookmark-btn" class="p1095-rbtn" type="button" aria-label="Bookmark item">☆ Save</button>
    </div>
  </div>
  <div id="p1095-reader-scroll">
    <div id="p1095-provenance-bar"></div>
    <div id="p1095-reader-content"></div>
    <div class="p1095-section-box">
      <strong style="color:#6ee7b7;font-size:13px;">Optional Practice Exercise (Non-Gating)</strong>
      <p style="font-size:13px;color:#cbd5e1;margin:6px 0;">Complete the worked calculation or reflection prompt above. Leaving this unchecked never blocks any academy, module, or lesson.</p>
      <label style="display:flex;align-items:center;gap:8px;font-size:14px;cursor:pointer;">
        <input type="checkbox" id="p1095-exercise-check" style="width:20px;height:20px;min-height:20px;" />
        <span>Mark optional practice exercise completed</span>
      </label>
    </div>
    <div class="p1095-section-box">
      <strong style="color:#f4c95d;font-size:13px;">Personal Study Notes (Saved Locally)</strong>
      <textarea id="p1095-reader-note-input" placeholder="Write key takeaways, formulas, or practice notes..."></textarea>
    </div>
  </div>
  <div id="p1095-reader-bottom">
    <button id="p1095-prev-btn" class="p1095-rbtn" type="button" aria-label="Previous lesson">‹ Prev</button>
    <button id="p1095-next-btn" class="p1095-rbtn" type="button" aria-label="Next lesson">Next ›</button>
    <button id="p1095-done-btn" class="p1095-rbtn" type="button" aria-label="Mark lesson read">✓ Done Reading</button>
    <button id="p1095-review-btn" class="p1095-primary-btn" type="button" aria-label="Move to weekly review">Move to Review →</button>
  </div>
</div>

<script id="p1095-wave3-data" type="application/json">{pack_json}</script>
<script id="p1095-wave3-script">
if ("caches" in window) {{
  caches.keys().then(function (names) {{
    names.forEach(function (n) {{ caches.delete(n); }});
  }}).catch(function () {{}});
}}
document.addEventListener("DOMContentLoaded", function () {{
  var APP_ID = "{app_type}";
  var STATE_KEY = "p1095_reader_state_v1_" + APP_ID;
  var state = {{ bookmarks: {{}}, read: {{}}, exercises: {{}}, notes: {{}}, fontSize: 16 }};
  try {{ state = Object.assign(state, JSON.parse(localStorage.getItem(STATE_KEY) || "{{}}")); }} catch (e) {{}}
  function saveState() {{ try {{ localStorage.setItem(STATE_KEY, JSON.stringify(state)); }} catch (e) {{}} }}

  document.documentElement.style.setProperty("--reader-font-size", (state.fontSize || 16) + "px");

  var packRaw = {{}};
  try {{ packRaw = JSON.parse(document.getElementById("p1095-wave3-data").textContent || "{{}}"); }} catch (e) {{}}
  var flatLessons = [];
  if (packRaw.academies) {{
    packRaw.academies.forEach(function (ac) {{
      (ac.modules || []).forEach(function (mod) {{
        (mod.topics || []).forEach(function (top) {{
          (top.lessons || []).forEach(function (les) {{
            flatLessons.push({{ academy: ac, module: mod, topic: top, lesson: les }});
          }});
        }});
      }});
    }});
  }}

  var reader = document.getElementById("p1095-reader");
  var readerScroll = document.getElementById("p1095-reader-scroll");
  var readerContent = document.getElementById("p1095-reader-content");
  var provBar = document.getElementById("p1095-provenance-bar");
  var noteInput = document.getElementById("p1095-reader-note-input");
  var exCheck = document.getElementById("p1095-exercise-check");
  var bookmarkBtn = document.getElementById("p1095-bookmark-btn");
  var doneBtn = document.getElementById("p1095-done-btn");
  var currentKey = "";
  var currentFlatIdx = -1;

  function syncMeta() {{
    if (!currentKey) return;
    bookmarkBtn.textContent = state.bookmarks[currentKey] ? "★ Saved" : "☆ Save";
    bookmarkBtn.classList.toggle("active", !!state.bookmarks[currentKey]);
    doneBtn.textContent = state.read[currentKey] ? "✓ Read Recorded" : "✓ Done Reading";
    doneBtn.classList.toggle("active", !!state.read[currentKey]);
    exCheck.checked = !!(state.exercises && state.exercises[currentKey]);
    noteInput.value = state.notes[currentKey] || "";
  }}

  noteInput.addEventListener("input", function () {{ if (currentKey) {{ state.notes[currentKey] = noteInput.value; saveState(); }} }});
  exCheck.addEventListener("change", function () {{ if (currentKey) {{ state.exercises[currentKey] = exCheck.checked; saveState(); renderExplorer(); }} }});
  bookmarkBtn.addEventListener("click", function () {{ if (currentKey) {{ state.bookmarks[currentKey] = !state.bookmarks[currentKey]; saveState(); syncMeta(); renderExplorer(); }} }});
  doneBtn.addEventListener("click", function () {{ if (currentKey) {{ state.read[currentKey] = !state.read[currentKey]; saveState(); syncMeta(); renderExplorer(); }} }});

  document.getElementById("p1095-font-dec").addEventListener("click", function () {{
    state.fontSize = Math.max(13, (state.fontSize || 16) - 1);
    document.documentElement.style.setProperty("--reader-font-size", state.fontSize + "px");
    saveState();
  }});
  document.getElementById("p1095-font-inc").addEventListener("click", function () {{
    state.fontSize = Math.min(22, (state.fontSize || 16) + 1);
    document.documentElement.style.setProperty("--reader-font-size", state.fontSize + "px");
    saveState();
  }});

  function closeReader(toReview) {{
    reader.style.display = "none";
    document.body.style.overflow = "";
    if (toReview) {{
      var rev = document.querySelector("textarea:not(#p1095-reader-note-input), #reviewInput, [id*='review' i]");
      if (rev) rev.scrollIntoView({{ behavior: "smooth", block: "center" }});
    }}
  }}
  document.getElementById("p1095-close-reader").addEventListener("click", function () {{ closeReader(false); }});
  document.getElementById("p1095-review-btn").addEventListener("click", function () {{ closeReader(true); }});

  function openStructuredLesson(idx) {{
    var item = flatLessons[idx];
    if (!item) return;
    currentFlatIdx = idx;
    var ac = item.academy, mod = item.module, top = item.topic, les = item.lesson;
    currentKey = les.id;
    provBar.innerHTML = '<span class="p1095-badge p1095-badge-ref">' + les.provenance + '</span>' +
      '<span class="p1095-badge p1095-badge-official">Status: ' + les.review_status + '</span>' +
      '<span class="p1095-badge" style="background:#1e293b;color:#cbd5e1;">Study Time: ' + les.study_time + '</span>';

    var html = '<div style="font-size:12px;color:#94a3b8;margin-bottom:4px;">' + ac.code + ': ' + ac.title + ' → ' + mod.title + ' → ' + top.title + '</div>';
    html += '<h2 style="color:#fff;margin-top:4px;">' + les.title + '</h2>';

    html += '<div class="p1095-section-box"><strong style="color:#f4c95d;">Learning Objectives</strong><ul>' +
      (les.objectives || []).map(function (o) {{ return '<li>' + o + '</li>'; }}).join('') + '</ul></div>';

    html += '<div class="p1095-section-box"><strong style="color:#38bdf8;">Core Theory & Mechanisms</strong>' +
      (les.theory || []).map(function (p) {{ return '<p>' + p + '</p>'; }}).join('') + '</div>';

    if (les.diagram_svg) {{
      html += '<div class="p1095-section-box"><strong style="color:#f4c95d;display:block;margin-bottom:8px;">Visual Diagram & Model</strong>' + les.diagram_svg + '</div>';
    }}

    if (les.formulas && les.formulas.length) {{
      html += '<div class="p1095-section-box"><strong style="color:#7dd3fc;">Formulas & Variable Definitions</strong>' +
        les.formulas.map(function (f) {{
          return '<div class="p1095-formula-box"><strong>' + f.name + '</strong><div class="p1095-formula-expr">' + f.expression + '</div>' +
            '<div style="font-size:13px;color:#cbd5e1;"><b>Variables:</b> ' + f.variables + '</div>' +
            '<div style="font-size:12px;color:#94a3b8;margin-top:4px;"><b>Assumptions:</b> ' + f.assumptions + '</div></div>';
        }}).join('') + '</div>';
    }}

    if (les.worked_example) {{
      html += '<div class="p1095-section-box"><strong style="color:#6ee7b7;">Step-by-Step Worked Example</strong><p><b>Scenario:</b> ' + les.worked_example.scenario + '</p><ol>' +
        (les.worked_example.steps || []).map(function (s) {{ return '<li>' + s + '</li>'; }}).join('') + '</ol></div>';
    }}

    if (les.decision_rules && les.decision_rules.length) {{
      html += '<div class="p1095-section-box"><strong style="color:#f4c95d;">Practical Decision Rules</strong><ul>' +
        les.decision_rules.map(function (r) {{ return '<li>' + r + '</li>'; }}).join('') + '</ul></div>';
    }}

    if (les.common_mistakes && les.common_mistakes.length) {{
      html += '<div class="p1095-section-box"><strong style="color:#fda4af;">Common Mistakes to Avoid</strong><ul>' +
        les.common_mistakes.map(function (m) {{ return '<li>' + m + '</li>'; }}).join('') + '</ul></div>';
    }}

    html += '<div class="p1095-section-box"><strong>Key Terms:</strong> ' + (les.key_terms || []).join(' · ') +
      '<p style="margin-top:8px;"><strong>Recap:</strong> ' + les.recap + '</p>' +
      '<div style="font-size:12px;color:#94a3b8;"><strong>References:</strong> ' + (les.references || []).join('; ') + '</div></div>';

    readerContent.innerHTML = html;
    syncMeta();
    readerScroll.scrollTop = 0;
    reader.style.display = "flex";
    document.body.style.overflow = "hidden";
  }}

  document.getElementById("p1095-prev-btn").addEventListener("click", function () {{
    if (currentFlatIdx > 0) openStructuredLesson(currentFlatIdx - 1);
  }});
  document.getElementById("p1095-next-btn").addEventListener("click", function () {{
    if (currentFlatIdx >= 0 && currentFlatIdx + 1 < flatLessons.length) openStructuredLesson(currentFlatIdx + 1);
  }});

  var activeFilter = "all";
  var activeAcademy = "all";
  var searchQuery = "";

  function renderExplorer() {{
    var container = document.getElementById("p1095-explorer-list");
    if (!container) return;
    if (!flatLessons.length) return;

    var filtered = flatLessons.map(function (item, idx) {{ return {{ item: item, idx: idx }}; }}).filter(function (wrap) {{
      var les = wrap.item.lesson;
      if (activeAcademy !== "all" && wrap.item.academy.id !== activeAcademy) return false;
      var hay = (wrap.item.academy.title + " " + wrap.item.module.title + " " + wrap.item.topic.title + " " + les.title + " " + (les.key_terms || []).join(" ")).toLowerCase();
      if (searchQuery && hay.indexOf(searchQuery) === -1) return false;
      if (activeFilter === "saved" && !state.bookmarks[les.id]) return false;
      if (activeFilter === "read" && !state.read[les.id]) return false;
      if (activeFilter === "unread" && state.read[les.id]) return false;
      return true;
    }});

    if (!filtered.length) {{
      container.innerHTML = '<div style="padding:12px;color:#94a3b8;font-size:14px;">No matching lessons found. Tap <b>All Lessons</b> or clear search above.</div>';
      return;
    }}

    container.innerHTML = filtered.map(function (wrap) {{
      var ac = wrap.item.academy, mod = wrap.item.module, top = wrap.item.topic, les = wrap.item.lesson;
      var readBadge = state.read[les.id] ? '<span class="p1095-badge p1095-badge-official">✓ Read</span>' : '';
      var bmBadge = state.bookmarks[les.id] ? '<span class="p1095-badge p1095-badge-ref">★ Saved</span>' : '';
      return '<div class="p1095-tree-card" data-flat-idx="' + wrap.idx + '">' +
        '<div><span class="p1095-badge p1095-badge-ref">' + ac.code + ' · ' + les.provenance + '</span>' + readBadge + bmBadge + '</div>' +
        '<div style="font-size:12px;color:#94a3b8;">' + mod.title + ' › ' + top.title + '</div>' +
        '<div style="font-size:15px;font-weight:700;color:#fff;margin-top:3px;">' + les.title + '</div>' +
        '<div style="font-size:12px;color:#cbd5e1;margin-top:4px;">Includes SVG Diagram · Formulas · Worked Example · Optional Exercise</div>' +
      '</div>';
    }}).join('');

    container.querySelectorAll(".p1095-tree-card").forEach(function (card) {{
      card.addEventListener("click", function () {{
        openStructuredLesson(parseInt(card.getAttribute("data-flat-idx"), 10));
      }});
    }});
  }}

  if (flatLessons.length) {{
    var headerEl = document.querySelector("header");
    var explorer = document.createElement("section");
    explorer.id = "p1095-explorer";
    explorer.innerHTML = '<div style="margin-bottom:8px;">' +
      '<strong style="color:#f4c95d;font-size:14px;">Full Reference Study Explorer (L02–L05 · Complete Theory, Formulas & SVG Diagrams)</strong>' +
      '</div>' +
      '<input id="p1095-search-input" type="search" aria-label="Search academies, modules, formulas, or lessons" placeholder="Search EOQ, TCO, Kraljic, Little\'s Law, OEE, Cpk..." />' +
      '<div class="p1095-filter-row" id="p1095-ac-chips">' +
        '<button type="button" class="p1095-chip active" data-ac="all">All (L02–L05)</button>' +
        '<button type="button" class="p1095-chip" data-ac="L02">L02 Supply Chain</button>' +
        '<button type="button" class="p1095-chip" data-ac="L03">L03 Procurement</button>' +
        '<button type="button" class="p1095-chip" data-ac="L04">L04 Operations</button>' +
        '<button type="button" class="p1095-chip" data-ac="L05">L05 Lean Six Sigma</button>' +
      '</div>' +
      '<div class="p1095-filter-row" id="p1095-status-chips">' +
        '<button type="button" class="p1095-chip active" data-filter="all">All Lessons (' + flatLessons.length + ')</button>' +
        '<button type="button" class="p1095-chip" data-filter="saved">★ Saved</button>' +
        '<button type="button" class="p1095-chip" data-filter="unread">Unread</button>' +
        '<button type="button" class="p1095-chip" data-filter="read">✓ Read</button>' +
      '</div>' +
      '<div id="p1095-explorer-list"></div>';
    if (headerEl && headerEl.parentNode) {{
      headerEl.parentNode.insertBefore(explorer, headerEl.nextSibling);
    }} else {{
      document.body.insertBefore(explorer, document.body.firstChild);
    }}
    document.getElementById("p1095-search-input").addEventListener("input", function (e) {{
      searchQuery = (e.target.value || "").trim().toLowerCase();
      renderExplorer();
    }});
    explorer.querySelectorAll("#p1095-ac-chips .p1095-chip").forEach(function (chip) {{
      chip.addEventListener("click", function () {{
        explorer.querySelectorAll("#p1095-ac-chips .p1095-chip").forEach(function (c) {{ c.classList.remove("active"); }});
        chip.classList.add("active");
        activeAcademy = chip.getAttribute("data-ac");
        renderExplorer();
      }});
    }});
    explorer.querySelectorAll("#p1095-status-chips .p1095-chip").forEach(function (chip) {{
      chip.addEventListener("click", function () {{
        explorer.querySelectorAll("#p1095-status-chips .p1095-chip").forEach(function (c) {{ c.classList.remove("active"); }});
        chip.classList.add("active");
        activeFilter = chip.getAttribute("data-filter");
        renderExplorer();
      }});
    }});
    renderExplorer();
  }}

  document.addEventListener("click", function (e) {{
    if (e.target.closest("#p1095-explorer, #p1095-reader, header, footer, form")) return;
    var target = e.target.closest("button, [role='button'], li, a, .lesson-item, .unit-item, .academy-item, .module-item");
    if (!target) return;
    var labelTxt = (target.innerText || "").trim();
    var low = labelTxt.toLowerCase();
    if (!labelTxt || low.includes("save") || low.includes("export") || low.includes("import") || low.includes("reset")) return;

    setTimeout(function () {{
      var candidates = Array.from(document.querySelectorAll(
        "#lessonDetail, #detailView, #lessonView, #contentView, #reader, [data-lesson-view], main section, main article, .card"
      ));
      var detail = null;
      for (var i = candidates.length - 1; i >= 0; i--) {{
        var el = candidates[i];
        if (el.closest("#p1095-reader, #p1095-explorer, header, footer")) continue;
        if (el.querySelector("textarea")) continue;
        var txt = (el.innerText || "").trim();
        if (txt.length >= 100 && txt.length <= 25000) {{ detail = el; break; }}
      }}
      if (detail) {{
        currentFlatIdx = -1;
        currentKey = labelTxt.slice(0, 100);
        var dLow = (detail.innerText || "").toLowerCase();
        var badges = (APP_ID === "leadership" && (dLow.includes("smu") || dLow.includes("bba") || dLow.includes("semester")))
          ? '<span class="p1095-badge p1095-badge-official">Official Curriculum Register (L01)</span>'
          : '<span class="p1095-badge p1095-badge-ref">Reference Study Material</span>';
        if (dLow.includes("pending")) badges += '<span class="p1095-badge p1095-badge-pending">Pending LMS Verification</span>';
        provBar.innerHTML = badges;
        readerContent.innerHTML = detail.innerHTML;
        readerContent.querySelectorAll("button, input, textarea").forEach(function (ctrl) {{
          var t = (ctrl.innerText || "").toLowerCase();
          if (t.includes("export") || t.includes("import")) ctrl.remove();
        }});
        syncMeta();
        readerScroll.scrollTop = 0;
        reader.style.display = "flex";
        document.body.style.overflow = "hidden";
      }}
    }}, 90);
  }});
}});
</script>
"""

if "p1095-wave3-style" not in html and "</body>" in html:
    html = html.replace("</body>", platform_patch + "\n</body>")
    html_path.write_text(html, encoding="utf-8")
    print("Patched Wave 2+3 Platform:", html_path)
