/* Verein Rosentau – Redesign: Interaktionen (ohne externe Abhängigkeiten) */
(function () {
  "use strict";

  var root = document.documentElement;

  /* ---------- Dark Mode ---------- */
  var themeBtn = document.querySelector(".theme-toggle");
  var storedTheme = null;
  try { storedTheme = localStorage.getItem("rt-theme"); } catch (e) {}
  var prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  var theme = storedTheme || (prefersDark ? "dark" : "light");
  root.setAttribute("data-theme", theme);

  function renderThemeBtn() {
    if (!themeBtn) return;
    var dark = root.getAttribute("data-theme") === "dark";
    themeBtn.setAttribute("aria-pressed", String(dark));
    themeBtn.setAttribute("aria-label", dark ? "Zum hellen Modus wechseln" : "Zum dunklen Modus wechseln");
    themeBtn.textContent = dark ? "☀️" : "🌙";
  }
  renderThemeBtn();

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("rt-theme", next); } catch (e) {}
      renderThemeBtn();
    });
  }

  /* ---------- Schriftgrösse ---------- */
  var FS_MIN = 0, FS_MAX = 3;
  var fsBtns = document.querySelectorAll(".font-size button");
  function currentFs() {
    var v = parseInt(root.getAttribute("data-fontsize") || "0", 10);
    return isNaN(v) ? 0 : v;
  }
  function applyFs(level) {
    level = Math.max(FS_MIN, Math.min(FS_MAX, level));
    if (level === 0) { root.removeAttribute("data-fontsize"); }
    else { root.setAttribute("data-fontsize", String(level)); }
    try { localStorage.setItem("rt-fs", String(level)); } catch (e) {}
    fsBtns.forEach(function (b) {
      var target = parseInt(b.getAttribute("data-fs"), 10);
      b.setAttribute("aria-pressed", String(target === level || (target === 0 && level === 0)));
    });
  }
  var storedFs = null;
  try { storedFs = parseInt(localStorage.getItem("rt-fs") || "0", 10); } catch (e) {}
  applyFs(isNaN(storedFs) ? 0 : storedFs);
  fsBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      var step = parseInt(b.getAttribute("data-fs"), 10);
      if (step === 0) { applyFs(0); } else { applyFs(currentFs() + step); }
    });
  });

  /* ---------- Mobile Navigation ---------- */
  var header = document.querySelector(".site-header");
  var navToggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && header.classList.contains("nav-open")) {
        header.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.focus();
      }
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        header.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 992 && header.classList.contains("nav-open")) {
        header.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- Aktiver Nav-Punkt ---------- */
  var file = (location.pathname.split("/").pop() || "index.html").toLowerCase();
  document.querySelectorAll("#site-nav a").forEach(function (a) {
    var href = a.getAttribute("href").split("/").pop().toLowerCase();
    if (href === file) { a.setAttribute("aria-current", "page"); }
  });

  /* ---------- Jahr im Footer ---------- */
  var yearEl = document.getElementById("year");
  if (yearEl) { yearEl.textContent = String(new Date().getFullYear()); }

  /* ---------- IBAN kopieren ---------- */
  var copyBtn = document.querySelector("[data-copy-iban]");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var iban = copyBtn.getAttribute("data-copy-iban");
      function done() {
        var old = copyBtn.textContent;
        copyBtn.textContent = "Kopiert ✓";
        setTimeout(function () { copyBtn.textContent = old; }, 2000);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(iban).then(done, function () { fallback(); });
      } else { fallback(); }
      function fallback() {
        var ta = document.createElement("textarea");
        ta.value = iban;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); done(); } catch (e) {}
        document.body.removeChild(ta);
      }
    });
  }

  /* ---------- Kontaktformular (mailto-Fallback ohne Backend) ---------- */
  var form = document.getElementById("kontakt-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var name = form.elements["name"].value.trim();
      var email = form.elements["email"].value.trim();
      var subject = form.elements["betreff"].value.trim() || "Anfrage über rosentau.ch";
      var message = form.elements["nachricht"].value.trim();
      var body = "Name: " + name + "\nE-Mail: " + email + "\n\n" + message;
      var status = document.getElementById("form-status");
      window.location.href = "mailto:info@rosentau.ch?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
      if (status) { status.textContent = "Ihr E-Mail-Programm wurde geöffnet. Vielen Dank!"; }
    });
  }
})();
