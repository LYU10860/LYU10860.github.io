/* mu-stats.js - consent-gated analytics for mulanyunfactory.com
   Google Analytics 4 + Microsoft Clarity are requested only after the visitor
   accepts, and only once the page is idle, so they never block first paint or LCP. */
(function () {
  "use strict";

  var GA_ID = "G-PVQ69TXKTR";
  var CLARITY_ID = "zy1p6tkaov";
  var CONSENT_KEY = "mu_consent_v1";
  var SAMPLE_KEY = "mu_clarity_sample";
  var started = false;

  function lsGet(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { window.localStorage.setItem(k, v); } catch (e) {} }
  function lsDel(k) { try { window.localStorage.removeItem(k); } catch (e) {} }

  function whenIdle(fn) {
    if (typeof window.requestIdleCallback === "function") {
      window.requestIdleCallback(fn, { timeout: 3000 });
    } else {
      window.setTimeout(fn, 1600);
    }
  }

  function loadGA() {
    if (window.__muGaLoaded) return;
    window.__muGaLoaded = 1;
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", GA_ID, { anonymize_ip: true, send_page_view: true });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    (document.head || document.documentElement).appendChild(s);
  }

  function loadClarity() {
    var pick = lsGet(SAMPLE_KEY);
    if (!pick) { pick = Math.random() < 0.5 ? "1" : "0"; lsSet(SAMPLE_KEY, pick); }
    if (pick !== "1") return;
    if (window.__muClarityLoaded) return;
    window.__muClarityLoaded = 1;
    window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    var t = document.createElement("script");
    t.async = true;
    t.src = "https://www.clarity.ms/tag/" + CLARITY_ID;
    (document.head || document.documentElement).appendChild(t);
  }

  function bindCtaTracking() {
    if (window.__muCtaBound) return;
    window.__muCtaBound = 1;
    document.addEventListener("click", function (ev) {
      var el = ev.target;
      while (el && el !== document && el.tagName !== "A") { el = el.parentNode; }
      if (!el || el.tagName !== "A") return;
      var href = el.getAttribute("href") || "";
      var label = "";
      if (/wa\.me|api\.whatsapp\.com|whatsapp\.com\/send/i.test(href)) label = "whatsapp";
      else if (/^mailto:/i.test(href)) label = "email";
      else if (/catalogue|catalog|\.pdf/i.test(href)) label = "catalogue";
      else if (el.className && /cta|primary|btn/i.test(el.className)) label = "cta_button";
      if (!label || typeof window.gtag !== "function") return;
      window.gtag("event", "cta_click", {
        cta_label: label,
        cta_text: String(el.textContent || "").replace(/\s+/g, " ").trim().slice(0, 60),
        page_path: window.location.pathname
      });
    }, true);
  }

  function start() {
    if (started) return;
    started = true;
    whenIdle(function () { loadGA(); bindCtaTracking(); loadClarity(); });
  }

  var STYLE =
    "#mu-consent{position:fixed;left:0;right:0;bottom:0;z-index:2147483000;background:#0b2545;color:#fff;" +
    "padding:14px 18px;display:flex;gap:14px;align-items:center;justify-content:space-between;flex-wrap:wrap;" +
    "box-shadow:0 -2px 14px rgba(0,0,0,.28);font:14px/1.55 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,'Microsoft YaHei',sans-serif}" +
    "#mu-consent p{margin:0;flex:1 1 520px;max-width:860px;color:#fff}" +
    "#mu-consent p b{color:#ffb46b}" +
    "#mu-consent a{color:#ffb46b;text-decoration:underline}" +
    ".mu-cbtn{display:flex;gap:10px;flex:0 0 auto}" +
    ".mu-cbtn button{cursor:pointer;font-size:14px;font-weight:600;padding:9px 20px;border-radius:6px;border:1px solid #fff;background:transparent;color:#fff}" +
    "#mu-acc{background:#e87722;border-color:#e87722;color:#fff}" +
    "#mu-dec{background:transparent;color:#fff}" +
    "@media(max-width:640px){#mu-consent{padding:12px 14px}.mu-cbtn{width:100%}.mu-cbtn button{flex:1;padding:11px 12px}#mu-consent p{font-size:13px}}";

  function showBar() {
    if (document.getElementById("mu-consent")) return;
    if (!document.getElementById("mu-consent-style")) {
      var st = document.createElement("style");
      st.id = "mu-consent-style";
      st.textContent = STYLE;
      (document.head || document.documentElement).appendChild(st);
    }
    var box = document.createElement("div");
    box.id = "mu-consent";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", "Cookie consent");
    box.innerHTML =
      '<p><b>Cookies.</b> We use analytics cookies (Google Analytics, Microsoft Clarity) to see how many buyers visit and which countries they come from, so we can improve this catalogue. No ad targeting, no data selling. ' +
      '<a href="/privacy.html">Privacy Policy</a></p>' +
      '<div class="mu-cbtn"><button id="mu-acc" type="button">Accept</button><button id="mu-dec" type="button">Decline</button></div>';
    (document.body || document.documentElement).appendChild(box);
    document.getElementById("mu-acc").onclick = function () {
      lsSet(CONSENT_KEY, "granted");
      if (box.parentNode) { box.parentNode.removeChild(box); }
      start();
    };
    document.getElementById("mu-dec").onclick = function () {
      lsSet(CONSENT_KEY, "denied");
      if (box.parentNode) { box.parentNode.removeChild(box); }
    };
  }

  function init() {
    // never show the banner or send hits from the owner's admin console
    if (window.location.pathname.indexOf("/admin/") > -1) return;

    var consent = lsGet(CONSENT_KEY);
    if (consent === "granted") { start(); }
    else if (!consent) { showBar(); }

    document.addEventListener("click", function (ev) {
      var el = ev.target;
      while (el && el !== document && !(el.getAttribute && el.getAttribute("data-mu-consent-open"))) { el = el.parentNode; }
      if (!el || el === document) return;
      ev.preventDefault();
      lsDel(CONSENT_KEY);
      showBar();
    }, true);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
