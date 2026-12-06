(function () {
  const STORAGE_KEY = "m2ex_layout_mode";
  const VALID_PREFS = new Set(["auto", "pc", "mobile"]);

  function detectAutoMode() {
    try {
      if (navigator.userAgentData && navigator.userAgentData.mobile) {
        return "mobile";
      }
    } catch (_) {}
    const ua = navigator.userAgent || "";
    const isMobileUA = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini|Mobile|Tablet/i.test(ua);
    const isCoarsePointer = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
    const isNarrow = window.innerWidth <= 1080;
    return (isMobileUA || isCoarsePointer || isNarrow) ? "mobile" : "pc";
  }

  function getPref() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved && VALID_PREFS.has(saved)) return saved;
    } catch (_) {}
    return "auto";
  }

  function applyLayout(pref) {
    const chosenPref = VALID_PREFS.has(pref) ? pref : getPref();
    const resolved = chosenPref === "auto" ? detectAutoMode() : chosenPref;
    const root = document.documentElement;
    const prev = root.dataset.layout;
    root.dataset.layoutPref = chosenPref;
    root.dataset.layout = resolved;
    updateToggleButtons(chosenPref, resolved);
    if (prev !== resolved) {
      try {
        window.dispatchEvent(new CustomEvent("m2ex:layoutchange", { detail: { pref: chosenPref, mode: resolved } }));
        window.dispatchEvent(new Event("resize"));
      } catch (_) {}
    }
    return resolved;
  }

  function setPref(pref) {
    const next = VALID_PREFS.has(pref) ? pref : "auto";
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch (_) {}
    return applyLayout(next);
  }

  function cyclePref() {
    const order = ["auto", "pc", "mobile"];
    const cur = getPref();
    const next = order[(order.indexOf(cur) + 1) % order.length];
    return setPref(next);
  }

  function labelFor(pref, resolved) {
    if (pref === "auto") {
      return resolved === "mobile" ? "🔄 自動 (行動)" : "🔄 自動 (PC)";
    }
    return pref === "mobile" ? "📱 行動版" : "🖥 PC 版";
  }

  function updateToggleButtons(pref, resolved) {
    document.querySelectorAll("[data-m2ex-layout-toggle]").forEach((btn) => {
      btn.textContent = labelFor(pref, resolved);
      btn.title = "切換版面模式：自動偵測 / 強制 PC 版 / 強制行動版";
    });
  }

  function initToggle(target) {
    const el = typeof target === "string" ? document.getElementById(target) : target;
    if (!el) return null;
    let btn = el.querySelector("[data-m2ex-layout-toggle]");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.className = "btn";
      btn.setAttribute("data-m2ex-layout-toggle", "1");
      btn.style.cssText = "font-size:12px;padding:5px 10px;white-space:nowrap;";
      btn.addEventListener("click", cyclePref);
      el.appendChild(btn);
    }
    updateToggleButtons(getPref(), document.documentElement.dataset.layout || detectAutoMode());
    return btn;
  }

  function injectSharedMobileSafetyCss() {
    if (document.getElementById("m2ex-mobile-safety")) return;
    const style = document.createElement("style");
    style.id = "m2ex-mobile-safety";
    style.textContent = `
      html, body { max-width: 100%; overflow-x: hidden; }
      html[data-layout="mobile"] main,
      html[data-layout="mobile"] section,
      html[data-layout="mobile"] aside,
      html[data-layout="mobile"] .main,
      html[data-layout="mobile"] .content,
      html[data-layout="mobile"] .card,
      html[data-layout="mobile"] .slot-card,
      html[data-layout="mobile"] .row { min-width: 0; max-width: 100%; }
      html[data-layout="mobile"] input:not([type="checkbox"]):not([type="radio"]):not([type="color"]),
      html[data-layout="mobile"] select,
      html[data-layout="mobile"] textarea { min-width: 0 !important; max-width: 100%; }
      html[data-layout="mobile"] table { display: block; width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; }
      html[data-layout="mobile"] pre,
      html[data-layout="mobile"] .log-box,
      html[data-layout="mobile"] code { overflow-wrap: anywhere; word-break: break-word; max-width: 100%; }
      html[data-layout="mobile"] iframe { max-width: 100%; }
      @media (max-width: 640px) {
        html[data-layout="mobile"] .card [style*="grid-template-columns"] { grid-template-columns: 1fr !important; }
        html[data-layout="mobile"] .filters { grid-template-columns: 1fr !important; }
        html[data-layout="mobile"] .proj-box { width: 100%; min-width: 0 !important; margin-left: 0 !important; }
      }
    `;
    (document.head || document.documentElement).appendChild(style);
  }

  injectSharedMobileSafetyCss();
  applyLayout(getPref());
  window.addEventListener("resize", () => {
    if (getPref() === "auto") applyLayout("auto");
  });

  window.M2EXLayout = {
    detectAutoMode,
    getPref,
    setPref,
    cyclePref,
    applyLayout,
    initToggle,
  };
})();
