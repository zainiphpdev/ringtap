(function () {
  "use strict";

  var root = document.documentElement;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };

  /* App links: every signup and sign in link is built from config.js. */
  var appUrl = String(window.RINGTAP_APP_URL || "").replace(/\/+$/, "");
  document.querySelectorAll("[data-app-path]").forEach(function (a) {
    if (appUrl) a.href = appUrl + a.getAttribute("data-app-path");
  });

  /* Footer year. */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* Theme toggle. */
  var toggle = document.querySelector("[data-theme-toggle]");
  function syncThemeLabel() {
    if (!toggle) return;
    var dark = root.dataset.theme === "dark";
    toggle.setAttribute("aria-label", dark ? "Switch to light theme" : "Switch to dark theme");
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", dark ? "#000000" : "#ffffff");
  }
  syncThemeLabel();
  if (toggle) {
    toggle.addEventListener("click", function () {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("rt-theme", root.dataset.theme); } catch (e) {}
      syncThemeLabel();
    });
  }

  /* Nav shadow once the page moves, using a sentinel instead of a scroll listener. */
  var nav = document.querySelector("[data-nav]");
  var hero = document.querySelector(".hero");
  if (nav && hero && "IntersectionObserver" in window) {
    var sentinel = document.createElement("div");
    sentinel.style.cssText = "position:absolute;top:0;left:0;width:1px;height:24px;pointer-events:none";
    document.body.prepend(sentinel);
    new IntersectionObserver(function (e) { nav.classList.toggle("is-scrolled", !e[0].isIntersecting); }).observe(sentinel);
  }

  /* Current section in the nav. */
  var navLinks = document.querySelectorAll("[data-nav-link]");
  if (navLinks.length && "IntersectionObserver" in window) {
    var current = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        navLinks.forEach(function (a) {
          var on = a.getAttribute("data-nav-link") === en.target.id;
          a.classList.toggle("is-current", on);
          if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    ["top", "features", "agents", "how", "pricing", "faq", "timeline"].forEach(function (id) {
      var s = document.getElementById(id);
      if (s) current.observe(s);
    });
  }

  /* Mobile menu: full height panel, links arrive one after another. */
  var menuBtn = document.querySelector("[data-menu-toggle]");
  var menu = document.querySelector("[data-mobile-menu]");
  if (menuBtn && menu) {
    var items = menu.querySelectorAll("nav > *");
    var step = Math.min(60, 400 / Math.max(items.length, 1));
    items.forEach(function (el, i) { el.style.transitionDelay = Math.round(i * step) + "ms"; });
    var closeMenu = function () {
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.setAttribute("aria-label", "Open menu");
      menu.classList.remove("is-open");
      document.body.style.overflow = "";
      setTimeout(function () { if (!menu.classList.contains("is-open")) menu.hidden = true; }, 500);
    };
    menuBtn.addEventListener("click", function () {
      if (menu.classList.contains("is-open")) return closeMenu();
      menu.hidden = false;
      menuBtn.setAttribute("aria-expanded", "true");
      menuBtn.setAttribute("aria-label", "Close menu");
      document.body.style.overflow = "hidden";
      void menu.offsetHeight; // apply the hidden state first so the fade and link entrance run
      menu.classList.add("is-open");
    });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) closeMenu(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("is-open")) { closeMenu(); menuBtn.focus(); } });
  }

  /* Hero entrance. */
  document.querySelectorAll("[data-hero-in]").forEach(function (el, i) { el.style.setProperty("--i", i); });
  requestAnimationFrame(function () { requestAnimationFrame(function () { document.body.classList.add("is-ready"); }); });

  /* Scroll reveals, once each, staggered among siblings. */
  var reveals = document.querySelectorAll("[data-reveal]");
  reveals.forEach(function (el) {
    var sibs = Array.prototype.filter.call(el.parentElement.children, function (c) { return c.hasAttribute("data-reveal"); });
    var i = sibs.indexOf(el);
    if (i > 0) el.style.setProperty("--d", Math.min(i * 80, 400) + "ms");
  });
  document.querySelectorAll(".tl__item").forEach(function (el, i) { el.style.setProperty("--i", i); });

  var liveHandlers = [];
  if ("IntersectionObserver" in window) {
    var revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("is-visible");
        revealIO.unobserve(en.target);
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    reveals.forEach(function (el) { revealIO.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Visibility helper for looping demos: they pause while off screen. */
  function watch(el, onChange) {
    if (!el) return;
    if (!("IntersectionObserver" in window)) return onChange(true);
    new IntersectionObserver(function (e) { onChange(e[0].isIntersecting); }, { threshold: 0.25 }).observe(el);
  }
  function gate(el) {
    var visible = false, waiters = [];
    watch(el, function (v) { visible = v; if (v) { waiters.splice(0).forEach(function (r) { r(); }); } });
    return function () { return visible ? Promise.resolve() : new Promise(function (r) { waiters.push(r); }); };
  }

  /* Hero: a live AI call that plays on a loop. */
  var demo = document.querySelector("[data-hero-demo]");
  if (demo) {
    var transcript = demo.querySelector("[data-transcript]");
    var wave = demo.querySelector("[data-wave]");
    var timerEl = demo.querySelector("[data-call-timer]");
    var walletEl = demo.querySelector("[data-wallet]");
    var booked = demo.querySelector("[data-booked]");
    var takeover = demo.querySelector("[data-takeover]");
    wave.querySelectorAll("i").forEach(function (b) { b.style.setProperty("--s", (0.35 + Math.random() * 0.65).toFixed(2)); });

    var script = [
      { who: "agent", text: "Hi, this is Ava from Harbor Realty. How can I help?" },
      { who: "caller", text: "I saw the house on Pine Street. Can I see it this week?" },
      { tool: "ph-magnifying-glass", text: "Found lead: Maya Ross, web form" },
      { who: "agent", text: "I have Thursday at 3:30 or Friday at 11. Which works for you?" },
      { who: "caller", text: "Thursday works." },
      { tool: "ph-calendar-check", text: "Booked Thu 3:30 PM with Daniel", booked: true },
      { who: "agent", text: "Done. You'll get a text reminder the day before." }
    ];

    function lineEl(l) {
      var li = document.createElement("li");
      var who = document.createElement("span");
      who.className = "who" + (l.who === "agent" ? " who--agent" : "");
      who.textContent = l.tool ? "" : l.who === "agent" ? "Ava" : "Caller";
      li.appendChild(who);
      var body = document.createElement("span");
      if (l.tool) {
        body.className = "tool";
        var ic = document.createElement("i");
        ic.className = "ph " + l.tool;
        ic.setAttribute("aria-hidden", "true");
        body.appendChild(ic);
        body.appendChild(document.createTextNode(" " + l.text));
      } else {
        body.textContent = l.text;
      }
      li.appendChild(body);
      return li;
    }

    var seconds = 0, cents = 4872, tick = null;
    function fmt(s) { return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); }
    function startClock() {
      stopClock();
      tick = setInterval(function () {
        seconds += 1;
        timerEl.textContent = fmt(seconds);
        if (seconds % 5 === 0) { cents -= 1; walletEl.textContent = "$" + (cents / 100).toFixed(2); }
      }, 1000);
    }
    function stopClock() { if (tick) clearInterval(tick); tick = null; }

    if (reduced) {
      script.forEach(function (l) { var li = lineEl(l); li.classList.add("is-in"); transcript.appendChild(li); });
      booked.classList.add("is-in");
      timerEl.textContent = "01:24";
    } else {
      var heroVisible = gate(demo);
      var heroOn = false;
      watch(demo, function (v) { heroOn = v; if (v && !tick && seconds) startClock(); if (!v) stopClock(); });
      (async function loop() {
        await wait(900);
        for (;;) {
          await heroVisible();
          transcript.textContent = "";
          booked.classList.remove("is-in");
          takeover.classList.remove("is-pulsing");
          seconds = 0; cents = 4872;
          timerEl.textContent = "00:00";
          walletEl.textContent = "$48.72";
          if (heroOn) startClock();
          for (var i = 0; i < script.length; i++) {
            await heroVisible();
            var l = script[i];
            var li = lineEl(l);
            transcript.appendChild(li);
            requestAnimationFrame(function (el) { return function () { el.classList.add("is-in"); }; }(li));
            if (l.booked) booked.classList.add("is-in");
            if (l.tool) { wave.classList.remove("is-talking", "is-caller"); await wait(1200); continue; }
            wave.classList.add("is-talking");
            wave.classList.toggle("is-caller", l.who === "caller");
            await wait(900 + l.text.length * 32);
            wave.classList.remove("is-talking", "is-caller");
            await wait(400);
          }
          takeover.classList.add("is-pulsing");
          await wait(3600);
          stopClock();
          transcript.querySelectorAll("li").forEach(function (li) { li.classList.remove("is-in"); });
          booked.classList.remove("is-in");
          await wait(700);
        }
      })();
    }
  }

  /* Lead timeline reveal is driven by .is-visible on the card. */

  /* AI story: the sticky visual follows the step in the middle of the screen. */
  var story = document.querySelector("[data-story]");
  if (story) {
    var steps = story.querySelectorAll("[data-step]");
    var panels = story.querySelectorAll("[data-panel]");
    var bar = story.querySelector("[data-story-bar]");
    var setStep = function (n) {
      steps.forEach(function (s) { s.classList.toggle("is-active", +s.getAttribute("data-step") === n); });
      panels.forEach(function (p) { p.classList.toggle("is-active", +p.getAttribute("data-panel") === n); });
      if (bar) bar.style.transform = "scaleX(" + (n + 1) / steps.length + ")";
    };
    if ("IntersectionObserver" in window) {
      var stepIO = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) setStep(+en.target.getAttribute("data-step")); });
      }, {
        // On phones the visual sticks to the top, so the active line sits lower, below it.
        rootMargin: window.matchMedia("(max-width: 860px)").matches ? "-70% 0px -29% 0px" : "-50% 0px -50% 0px"
      });
      steps.forEach(function (s) { stepIO.observe(s); });
    }
  }

  /* Tagline: each word lights up as it crosses a line 65% down the screen. */
  var tagline = document.querySelector("[data-tagline]");
  if (tagline) {
    var words = tagline.textContent.trim().split(/\s+/);
    tagline.textContent = "";
    var spans = words.map(function (w, i) {
      var s = document.createElement("span");
      s.className = "w";
      s.textContent = w;
      tagline.appendChild(s);
      if (i < words.length - 1) tagline.appendChild(document.createTextNode(" "));
      return s;
    });
    if (reduced) {
      spans.forEach(function (s) { s.classList.add("is-on"); });
    } else {
      var ticking = false;
      var update = function () {
        ticking = false;
        var box = tagline.getBoundingClientRect();
        if (box.bottom < -200 || box.top > window.innerHeight + 200) return;
        var line = window.innerHeight * 0.65;
        var lineHeight = parseFloat(getComputedStyle(tagline).lineHeight) || 48;
        // A word's position: its line, plus how far along that line it sits,
        // so words light up left to right instead of a whole line at once.
        spans.forEach(function (s) {
          var r = s.getBoundingClientRect();
          var along = (r.left - box.left) / Math.max(box.width, 1);
          s.classList.toggle("is-on", r.top + along * lineHeight * 1.5 < line);
        });
      };
      var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
      window.addEventListener("scroll", onScroll, { passive: true });
      window.addEventListener("resize", onScroll, { passive: true });
      update();
    }
  }

  /* Bento cards come alive when they scroll in. */
  document.querySelectorAll("[data-live]").forEach(function (card) {
    if (!("IntersectionObserver" in window) || reduced) { card.classList.add("is-live"); return; }
    var io = new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { card.classList.add("is-live"); io.disconnect(); }
    }, { threshold: 0.35 });
    io.observe(card);
  });

  /* Dialer: types a number, presses the keys, then calls. */
  var dial = document.querySelector("[data-dial]");
  if (dial) {
    var pad = dial.parentElement.querySelectorAll(".dialer__pad i");
    var callBtn = dial.parentElement.querySelector(".dialer__call");
    var number = "512 555 0148";
    if (reduced) {
      dial.textContent = "+1 " + number;
    } else {
      var dialVisible = gate(dial);
      (async function () {
        for (;;) {
          await dialVisible();
          dial.textContent = "+1 ";
          callBtn.classList.remove("is-calling");
          await wait(600);
          for (var i = 0; i < number.length; i++) {
            var ch = number[i];
            dial.textContent += ch;
            if (ch !== " ") {
              var key = Array.prototype.find.call(pad, function (k) { return k.textContent === ch; });
              if (key) { key.classList.add("is-press"); setTimeout(function (k) { return function () { k.classList.remove("is-press"); }; }(key), 220); }
            }
            await wait(ch === " " ? 120 : 210);
          }
          await wait(400);
          callBtn.classList.add("is-calling");
          await wait(2600);
        }
      })();
    }
  }

  /* Texting: bubbles arrive one by one. */
  var chat = document.querySelector("[data-chat]");
  if (chat) {
    var bubbles = chat.querySelectorAll(".bubble");
    if (reduced) {
      bubbles.forEach(function (b) { b.classList.add("is-in"); });
    } else {
      var chatVisible = gate(chat);
      (async function () {
        for (;;) {
          await chatVisible();
          for (var i = 0; i < bubbles.length; i++) { await chatVisible(); bubbles[i].classList.add("is-in"); await wait(1100); }
          await wait(2800);
          bubbles.forEach(function (b) { b.classList.remove("is-in"); });
          await wait(700);
        }
      })();
    }
  }

  /* Inbox: the unread thread moves as new replies come in. */
  var inbox = document.querySelector(".inbox");
  if (inbox && !reduced) {
    var rows = inbox.querySelectorAll("li");
    var inboxVisible = gate(inbox);
    var n = 0;
    (async function () {
      for (;;) {
        await inboxVisible();
        await wait(2400);
        rows[n].classList.remove("is-unread");
        n = (n + 1) % rows.length;
        rows[n].classList.add("is-unread");
      }
    })();
  }
})();
