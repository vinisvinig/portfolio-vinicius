/* Portfólio Vinícius - interações */
(function () {
  "use strict";
  var BASE = window.SITE_BASE || "";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Movimento com mola (os mesmos valores do Framer) ----------
     Cada elemento animado guarda x, y, rotação, escala e opacidade e anda até
     o alvo com uma mola. Dá pra interromper no meio (hover, arrastar). */
  var SPRING = {
    appear: { k: 300, c: 24, m: 4 },   // entrada dos elementos
    hover: { k: 400, c: 30, m: 1 },    // post-its e cards no hover
    icon: { k: 307, c: 21, m: 3 }      // ícones sociais
  };
  var PROPS = ["x", "y", "r", "s", "o"];
  var active = [];
  var running = false;

  function Mover(el, init, base) {
    this.el = el;
    this.base = base;
    this.v = {}; this.vel = {}; this.t = {};
    for (var i = 0; i < 5; i++) {
      var k = PROPS[i];
      this.v[k] = init[k]; this.t[k] = base[k]; this.vel[k] = 0;
    }
    this.sp = SPRING.appear;
    this.render();
  }
  Mover.prototype.go = function (target, sp) {
    for (var k in target) this.t[k] = target[k];
    if (sp) this.sp = sp;
    if (active.indexOf(this) < 0) active.push(this);
    if (!running) { running = true; last = 0; requestAnimationFrame(tick); }
  };
  Mover.prototype.set = function (vals) {
    for (var k in vals) { this.v[k] = vals[k]; this.t[k] = vals[k]; this.vel[k] = 0; }
    this.render();
  };
  Mover.prototype.render = function () {
    var v = this.v, st = this.el.style;
    st.transform = "translate(" + v.x.toFixed(2) + "px," + v.y.toFixed(2) + "px) rotate(" + v.r.toFixed(2) + "deg) scale(" + v.s.toFixed(4) + ")";
    st.opacity = Math.max(0, Math.min(1, v.o)).toFixed(3);
  };
  Mover.prototype.step = function (dt) {
    var sp = this.sp, done = true;
    for (var i = 0; i < 5; i++) {
      var k = PROPS[i], x = this.v[k], t = this.t[k], vel = this.vel[k];
      var a = (-sp.k * (x - t) - sp.c * vel) / sp.m;
      vel += a * dt; x += vel * dt;
      var tol = k === "s" || k === "o" ? 0.0005 : 0.01;
      if (Math.abs(x - t) < tol && Math.abs(vel) < tol * 10) { x = t; vel = 0; } else done = false;
      this.v[k] = x; this.vel[k] = vel;
    }
    return done;
  };
  var last = 0;
  function tick(now) {
    var dt = last ? Math.min((now - last) / 1000, 0.05) : 1 / 60;
    last = now;
    var n = Math.max(1, Math.ceil(dt / 0.004)), h = dt / n;
    active = active.filter(function (m) {
      var done = false;
      for (var i = 0; i < n; i++) done = m.step(h);
      m.render();
      return !done;
    });
    if (active.length) requestAnimationFrame(tick); else running = false;
  }

  function num(el, name, def) {
    var v = el.getAttribute(name);
    return v === null || v === "" ? def : parseFloat(v);
  }
  function mover(el) {
    if (el._m) return el._m;
    var r = num(el, "data-r", 0);
    var base = { x: 0, y: 0, r: r, s: 1, o: 1 };
    var init = { x: 0, y: 40, r: r, s: 1, o: 0 };
    var enter = el.getAttribute("data-enter");
    if (enter) {
      var e = enter.split(",").map(parseFloat);
      init = { x: e[0], y: e[1], r: e[2], s: 1, o: e[3] };
    }
    if (reduce || !io || !el.classList.contains("rv")) init = base;
    el._m = new Mover(el, init, base);
    return el._m;
  }

  /* ---------- Entrada dos elementos (aparecem quando metade está na tela) ---------- */
  function onView(entries, obs) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var vh = window.innerHeight;
      // como no Framer: aparece com metade na tela. Blocos grandes (cards no
      // celular, textos longos) aparecem assim que o topo entra bem na tela.
      var big = e.boundingClientRect.height > vh * 0.3 && e.boundingClientRect.top < vh * 0.85;
      if (e.intersectionRatio < 0.5 && !big) return;
      obs.unobserve(e.target);
      var m = mover(e.target);
      setTimeout(function () {
        m.go({ x: m.base.x, y: m.base.y, r: m.base.r, s: 1, o: 1 }, SPRING.appear);
        e.target.classList.add("in");
      }, num(e.target, "data-d", 0) * 1000);
    });
  }
  var steps = [];
  for (var si = 0; si <= 20; si++) steps.push(si / 20);
  var io = "IntersectionObserver" in window ? new IntersectionObserver(onView, { threshold: steps }) : null;

  function reveal(root) {
    (root || document).querySelectorAll(".rv:not(.in)").forEach(function (el) {
      var m = mover(el);
      if (!io || reduce) { m.set(m.base); el.classList.add("in"); }
      else if (el.hasAttribute("data-now")) {
        // post-its do topo: entram logo ao abrir a página, como no Framer (mesmo fora da tela no celular)
        setTimeout(function () { m.go({ x: m.base.x, y: m.base.y, r: m.base.r, s: 1, o: 1 }, SPRING.appear); el.classList.add("in"); }, num(el, "data-d", 0) * 1000);
      }
      else io.observe(el);
    });
  }
  reveal();

  /* ---------- Post-its: crescem e giram no hover, e dá pra arrastar ---------- */
  document.querySelectorAll(".sticky").forEach(function (el) {
    var m = mover(el);
    var hr = num(el, "data-hr", m.base.r);
    var drag = null, over = false;
    function rest() { m.go({ s: 1, r: m.base.r }, SPRING.hover); }
    el.addEventListener("pointerenter", function (ev) {
      over = true;
      if (ev.pointerType === "mouse" && !reduce) m.go({ s: 1.1, r: hr }, SPRING.hover);
    });
    el.addEventListener("pointerleave", function () { over = false; if (!drag) rest(); });
    el.addEventListener("pointerdown", function (ev) {
      if (ev.button !== 0) return;
      ev.preventDefault();
      el.setPointerCapture(ev.pointerId);
      drag = { x: ev.clientX - m.v.x, y: ev.clientY - m.v.y };
      el.classList.add("dragging");
    });
    el.addEventListener("pointermove", function (ev) {
      if (!drag) return;
      var x = ev.clientX - drag.x, y = ev.clientY - drag.y;
      m.v.x = m.t.x = x; m.v.y = m.t.y = y; m.vel.x = m.vel.y = 0;
      m.base.x = x; m.base.y = y;
      m.render();
    });
    function end() {
      if (!drag) return;
      drag = null; el.classList.remove("dragging");
      if (!over) rest();
    }
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
  });

  /* ---------- Cards de conteúdo: sobem 4px no hover ---------- */
  document.querySelectorAll(".post").forEach(function (el) {
    el.addEventListener("pointerenter", function (ev) {
      if (ev.pointerType !== "mouse" || reduce) return;
      var m = mover(el);
      if (el.classList.contains("in")) m.go({ y: -4 }, SPRING.hover);
    });
    el.addEventListener("pointerleave", function () {
      var m = el._m;
      if (m && el.classList.contains("in")) m.go({ y: 0 }, SPRING.hover);
    });
  });

  /* ---------- Ícones sociais: giram, crescem e o ícone vira seta ---------- */
  document.querySelectorAll(".soc").forEach(function (el) {
    var box = el.querySelector(".soc-in"), a = el.querySelector(".ic"), b = el.querySelector(".arr");
    if (!box || !a || !b || reduce) return;
    var mb = new Mover(box, { x: 0, y: 0, r: 0, s: 1, o: 1 }, { x: 0, y: 0, r: 0, s: 1, o: 1 });
    var ma = new Mover(a, { x: 0, y: 0, r: 0, s: 1, o: 1 }, { x: 0, y: 0, r: 0, s: 1, o: 1 });
    var mr = new Mover(b, { x: 0, y: 0, r: 0, s: 0.667, o: 0 }, { x: 0, y: 0, r: 0, s: 0.667, o: 0 });
    el.addEventListener("pointerenter", function (ev) {
      if (ev.pointerType !== "mouse") return;
      mb.go({ r: -10, s: 1.1 }, SPRING.icon); ma.go({ s: 0.667, o: 0 }, SPRING.icon); mr.go({ s: 1, o: 1 }, SPRING.icon);
    });
    el.addEventListener("pointerleave", function () {
      mb.go({ r: 0, s: 1 }, SPRING.icon); ma.go({ s: 1, o: 1 }, SPRING.icon); mr.go({ s: 0.667, o: 0 }, SPRING.icon);
    });
  });

  /* ---------- Animações Lottie (as mesmas do Framer) ---------- */
  var cache = {};
  function getJSON(name) {
    if (!cache[name]) cache[name] = fetch(BASE + "/assets/lottie/" + name + ".json").then(function (r) { return r.json(); });
    return cache[name];
  }
  function initLottie(el) {
    if (el._anim || !window.lottie) return;
    var mode = el.getAttribute("data-play") || "load";
    getJSON(el.getAttribute("data-lottie")).then(function (data) {
      var anim = window.lottie.loadAnimation({
        container: el, renderer: "svg", loop: false, autoplay: false,
        animationData: JSON.parse(JSON.stringify(data)),
        rendererSettings: { preserveAspectRatio: "xMidYMid meet" }
      });
      el._anim = anim;
      anim.addEventListener("DOMLoaded", function () {
        var last = anim.totalFrames - 1;
        if (reduce) { anim.goToAndStop(last, true); return; }
        var sp = parseFloat(el.getAttribute("data-speed") || "1"); if (sp !== 1) anim.setSpeed(sp);
        if (mode === "load") anim.play();
        else if (mode === "loop") {
          // como o componente Lottie do Framer: fica repetindo (tracinhos "vivos")
          anim.loop = true;
          if (!io) return anim.play();
          new IntersectionObserver(function (es) {
            if (es[0].isIntersecting) anim.play(); else anim.pause();
          }).observe(el);
        }
        else if (mode === "view") {
          if (!io) return anim.play();
          var o = new IntersectionObserver(function (es) {
            if (es[0].isIntersecting) { anim.play(); o.disconnect(); }
          }, { threshold: 0.4 });
          o.observe(el);
        } else {
          anim.goToAndStop(mode === "hover" ? last : 0, true);
          var host = el.closest("a, button, .pcard") || el.parentElement;
          host.addEventListener("mouseenter", function () { anim.goToAndPlay(0, true); });
          if (mode === "hover-loop") anim.loop = true;  // componente Lottie do Framer repete por padrão
          if (mode === "hover-once" || mode === "hover-loop") host.addEventListener("mouseleave", function () { anim.goToAndStop(0, true); });
        }
      });
    });
  }
  function lottieAll() {
    document.querySelectorAll("[data-lottie]").forEach(function (el) {
      if (!io) return initLottie(el);
      var o = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { initLottie(el); o.disconnect(); }
      }, { rootMargin: "300px" });
      o.observe(el);
    });
  }
  if (window.lottie) lottieAll(); else window.addEventListener("load", lottieAll);

  /* ---------- Menu do celular ---------- */
  var mnav = document.querySelector(".mnav");
  if (mnav) {
    var mbtn = mnav.querySelector(".mnav-btn");
    mbtn.addEventListener("click", function () {
      var open = mnav.classList.toggle("open");
      mbtn.setAttribute("aria-expanded", open);
      mbtn.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
      mnav.querySelector(".i-open").hidden = open;
      mnav.querySelector(".i-close").hidden = !open;
      mnav.querySelectorAll(".mnav-menu a").forEach(function (a, i) { a.style.transitionDelay = open ? i * 40 + "ms" : "0ms"; });
    });
    mnav.querySelectorAll(".mnav-menu a").forEach(function (a) {
      a.addEventListener("click", function () { if (mnav.classList.contains("open")) mbtn.click(); });
    });
  }

  /* ---------- Busca ---------- */
  var srch = document.querySelector(".srch");
  var input = srch && srch.querySelector("input");
  var res = srch && srch.querySelector(".srch-res");
  var clear = srch && srch.querySelector(".srch-clear");
  var index = null, sel = -1;
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function openSearch() {
    if (!srch) return;
    srch.classList.add("open");
    input.value = ""; render(); setTimeout(function () { input.focus(); }, 30);
    if (!index) fetch(BASE + "/assets/search.json").then(function (r) { return r.json(); }).then(function (d) { index = d; render(); });
  }
  function closeSearch() { srch.classList.remove("open"); }
  function render() {
    var q = norm(input.value.trim());
    clear.hidden = !q;
    sel = -1;
    if (!q) { res.innerHTML = ""; return; }
    if (!index) { res.innerHTML = '<p class="srch-empty">Carregando...</p>'; return; }
    var words = q.split(/\s+/);
    var hits = index.map(function (it) {
      var t = norm(it.t), x = norm(it.x), score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        if (t.indexOf(w) > -1) score += t.indexOf(w) === 0 ? 30 : 20;
        else if (x.indexOf(w) > -1) score += 5;
        else return null;
      }
      return { it: it, s: score };
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 12);
    if (!hits.length) { res.innerHTML = '<p class="srch-empty">Nada encontrado.</p>'; return; }
    res.innerHTML = hits.map(function (h) {
      var d = document.createElement("div"); d.textContent = h.it.t;
      var ext = /^https?:/.test(h.it.u);
      return '<a href="' + (ext ? h.it.u : BASE + h.it.u) + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + "><b>" + d.innerHTML + "</b><small>" + (ext ? "Figma Community" : h.it.u) + "</small></a>";
    }).join("");
  }
  if (srch) {
    document.querySelectorAll(".js-search").forEach(function (b) { b.addEventListener("click", openSearch); });
    input.addEventListener("input", render);
    clear.addEventListener("click", function () { input.value = ""; render(); input.focus(); });
    srch.addEventListener("click", function (e) { if (e.target === srch) closeSearch(); });
    document.addEventListener("keydown", function (e) {
      var open = srch.classList.contains("open");
      if ((e.key === "k" && (e.metaKey || e.ctrlKey)) || (e.key === "/" && !open && !/INPUT|TEXTAREA/.test(document.activeElement.tagName))) {
        e.preventDefault(); openSearch(); return;
      }
      if (!open) return;
      var links = res.querySelectorAll("a");
      if (e.key === "Escape") closeSearch();
      else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!links.length) return;
        sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach(function (l, i) { l.classList.toggle("sel", i === sel); });
        links[sel].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter" && links.length) {
        e.preventDefault(); (links[sel] || links[0]).click();
      }
    });
  }

  /* ---------- Conteúdos: filtro por categoria ---------- */
  var panel = document.querySelector(".panel");
  var pillsBox = document.querySelector(".panel-pills");
  if (panel && pillsBox) {
    var cat = new URLSearchParams(location.search).get("categoria") || "";
    var apply = function (push) {
      var valid = false;
      pillsBox.querySelectorAll(".pill").forEach(function (p) { if (p.getAttribute("data-cat") === cat) valid = true; });
      if (!valid) cat = "";
      pillsBox.querySelectorAll(".pill").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-cat") === cat); });
      panel.querySelectorAll(".post").forEach(function (card) {
        var cs = (card.getAttribute("data-cats") || "").split("|");
        card.hidden = !!cat && cs.indexOf(cat) < 0;
      });
      reveal(panel);
      if (push) history.replaceState(null, "", location.pathname + (cat ? "?categoria=" + encodeURIComponent(cat) : ""));
    };
    pillsBox.querySelectorAll(".pill").forEach(function (p) {
      p.addEventListener("click", function () { cat = p.getAttribute("data-cat"); apply(true); });
    });
    apply(false);
  }

  /* ---------- Formulário de contato ---------- */
  document.querySelectorAll(".form").forEach(function (form) {
    var msg = form.querySelector(".form-msg");
    var btn = form.querySelector("button");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = Array.prototype.every.call(form.querySelectorAll("[required]"), function (f) { return f.checkValidity(); });
      if (!ok) {
        form.classList.remove("shake"); void form.offsetWidth; form.classList.add("shake");
        msg.textContent = "Preencha nome, e-mail válido e mensagem.";
        return;
      }
      /* Envio por ajax (formsubmit.co/ajax/): a pessoa continua no portfólio.
         Antes travava em "Enviando..." porque o formulário ainda não estava ativado no FormSubmit
         e o ajax não respondia. Agora tem limite de 15 s e mensagem de erro com o e-mail. */
      btn.disabled = true; btn.textContent = "Enviando..."; msg.textContent = ""; form.classList.remove("ok", "err");
      var mail = form.action.split("/").pop();
      var ctrl = "AbortController" in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 15000);
      var data = new FormData(form); data.delete("_next");
      fetch(form.action.replace("formsubmit.co/", "formsubmit.co/ajax/"), {
        method: "POST", headers: { Accept: "application/json" }, body: data, signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) { return r.json(); }).then(function (j) {
        clearTimeout(timer);
        if (String(j.success) !== "true") throw new Error(j.message || "falhou");
        form.reset(); form.classList.add("ok");
        btn.textContent = "Enviado ✓";
        msg.textContent = "Obrigado! Recebi tua mensagem e respondo em breve.";
        setTimeout(function () { btn.disabled = false; btn.textContent = "Enviar"; form.classList.remove("ok"); }, 6000);
      }).catch(function () {
        clearTimeout(timer);
        form.classList.add("err"); btn.disabled = false; btn.textContent = "Tentar de novo";
        msg.innerHTML = 'Não consegui enviar agora. Tenta de novo ou escreve direto para <a href="mailto:' + mail + '">' + mail + "</a>.";
      });
    });
    window.addEventListener("pageshow", function () { btn.disabled = false; if (btn.textContent === "Enviando...") btn.textContent = "Enviar"; });
  });
})();

/* ---------- Modo escuro: ao abrir segue o sistema; o botão vale só pra esta aba ---------- */
(function () {
  var root = document.documentElement, mq = window.matchMedia("(prefers-color-scheme: dark)");
  function saved() { try { return sessionStorage.getItem("tema"); } catch (e) { return null; } }
  function apply(dark) { root.classList.toggle("dark", dark); }
  document.querySelectorAll(".js-theme").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var dark = !root.classList.contains("dark");
      apply(dark);
      try { sessionStorage.setItem("tema", dark ? "escuro" : "claro"); } catch (err) {}
    });
  });
  var onSys = function (e) { if (!saved()) apply(e.matches); };
  if (mq.addEventListener) mq.addEventListener("change", onSys); else if (mq.addListener) mq.addListener(onSys);
})();
