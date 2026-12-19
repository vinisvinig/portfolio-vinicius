/* Portfólio Vinícius - interações */
(function () {
  "use strict";
  var BASE = window.SITE_BASE || "";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Entrada dos elementos (com escalonamento) ---------- */
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
    var batch = entries.filter(function (e) { return e.isIntersecting; });
    batch.forEach(function (e, i) {
      e.target.style.transitionDelay = Math.min(i * 80, 400) + "ms";
      e.target.classList.add("in");
      io.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }) : null;

  function reveal(root) {
    (root || document).querySelectorAll(".rv:not(.in)").forEach(function (el) {
      if (!io || reduce) el.classList.add("in"); else io.observe(el);
    });
  }
  reveal();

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
        if (mode === "load") anim.play();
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
          if (mode === "hover-once") host.addEventListener("mouseleave", function () { anim.goToAndStop(0, true); });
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
      return '<a href="' + BASE + h.it.u + '"><b>' + d.innerHTML + "</b><small>" + h.it.u + "</small></a>";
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

  /* ---------- Conteúdos: abas e categorias ---------- */
  var tabs = document.querySelectorAll(".tab");
  if (tabs.length) {
    var params = new URLSearchParams(location.search);
    var state = { aba: params.get("aba") || "", cat: params.get("categoria") || "" };
    if (["", "livros", "figma"].indexOf(state.aba) < 0) state.aba = "";
    var apply = function (push) {
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-aba") === state.aba;
        t.classList.toggle("on", on); t.setAttribute("aria-selected", on);
      });
      document.querySelectorAll(".panel").forEach(function (p) { p.hidden = p.getAttribute("data-aba") !== state.aba; });
      document.querySelectorAll(".panel-pills").forEach(function (p) { p.hidden = p.getAttribute("data-for") !== state.aba; });
      var pillsBox = document.querySelector('.panel-pills[data-for="' + state.aba + '"]');
      var panel = document.querySelector('.panel[data-aba="' + state.aba + '"]');
      if (pillsBox) {
        var valid = false;
        pillsBox.querySelectorAll(".pill").forEach(function (p) { if (p.getAttribute("data-cat") === state.cat) valid = true; });
        if (!valid) state.cat = "";
        pillsBox.querySelectorAll(".pill").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-cat") === state.cat); });
      } else state.cat = "";
      panel.querySelectorAll(".post").forEach(function (card) {
        var cs = (card.getAttribute("data-cats") || "").split("|");
        card.hidden = !!state.cat && cs.indexOf(state.cat) < 0;
      });
      var sub = document.querySelector(".page-head .sub");
      if (sub) sub.textContent = sub.getAttribute("data-sub-" + state.aba);
      document.title = { "": "Artigos", figma: "Arquivos Figma", livros: "Livros que recomendo" }[state.aba] + " | Conteúdos";
      reveal(panel);
      if (push) {
        var q = new URLSearchParams();
        if (state.aba) q.set("aba", state.aba);
        if (state.cat) q.set("categoria", state.cat);
        history.replaceState(null, "", location.pathname + (q.toString() ? "?" + q : ""));
      }
    };
    tabs.forEach(function (t) {
      t.addEventListener("click", function () { state.aba = t.getAttribute("data-aba"); state.cat = ""; apply(true); });
    });
    document.querySelectorAll(".pill").forEach(function (p) {
      p.addEventListener("click", function () { state.cat = p.getAttribute("data-cat"); apply(true); });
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
      btn.disabled = true; btn.textContent = "Enviando...";
      fetch(form.action.replace("formsubmit.co/", "formsubmit.co/ajax/"), {
        method: "POST", headers: { Accept: "application/json" }, body: new FormData(form)
      }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function () {
        form.reset(); btn.textContent = "Enviado ✓"; msg.textContent = "Obrigado! Respondo em breve.";
        setTimeout(function () { btn.disabled = false; btn.textContent = "Enviar"; }, 4000);
      }).catch(function () {
        btn.disabled = false; btn.textContent = "Enviar";
        msg.innerHTML = 'Não consegui enviar agora. Escreva direto para <a href="mailto:' + form.action.split("/").pop() + '">' + form.action.split("/").pop() + "</a>.";
      });
    });
  });
})();
