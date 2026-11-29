/* Tarot Vivo (29/11/2026, pedido dele): em cada página de carta, a carta estática ao lado da carta viva.
   O vídeo anda sozinho, sem som, quando aparece no ecrã; «Ouvir a carta» liga o som e recomeça.
   Também serve a página /tarot-vivo (galeria, «tire uma carta viva»). */
(function () {
  var css = ".tv-par{display:flex;gap:.9rem;justify-content:center;align-items:flex-start;margin:.4rem auto 1rem;max-width:24rem}" +
    ".tv-f{flex:1;margin:0;max-width:11.5rem;text-align:center}" +
    ".tv-q{position:relative;aspect-ratio:3/5;border-radius:.9rem;overflow:hidden;border:2px solid #f2c96b;box-shadow:0 0 22px rgba(242,201,107,.35),0 10px 30px #0008;background:#12081f}" +
    ".tv-q img,.tv-q video{width:100%!important;height:100%!important;object-fit:cover;display:block;margin:0!important;border-radius:0!important;box-shadow:none!important}" +
    ".tv-f figcaption{font:600 .8rem/1.3 Inter,system-ui,sans-serif;color:#f2dba0;margin-top:.45rem;letter-spacing:.3px}" +
    ".tv-viva .tv-q{border-color:#ffe2a0;animation:tvbrilho 3s ease-in-out infinite}" +
    "@keyframes tvbrilho{50%{box-shadow:0 0 34px rgba(255,226,160,.6),0 10px 30px #0008}}" +
    ".tv-som{position:absolute;left:50%;bottom:.55rem;transform:translateX(-50%);white-space:nowrap;font:700 .78rem Inter,system-ui,sans-serif;color:#2a1245;" +
    "background:linear-gradient(135deg,#ffe2a0,#f2c96b);border:0;border-radius:999px;padding:.45rem .8rem;cursor:pointer;box-shadow:0 4px 14px #0009}" +
    ".tv-selo{position:absolute;top:.45rem;left:.45rem;font:700 .62rem Inter,system-ui,sans-serif;letter-spacing:1px;color:#2a1245;background:#ffe2a0;border-radius:999px;padding:.2rem .5rem}" +
    ".tv-mais{text-align:center;margin:0 0 1.2rem}.tv-mais a{display:inline-block;font:700 .88rem Inter,system-ui,sans-serif;color:#ffe2a0;border:1px dashed #f2c96b99;border-radius:.8rem;padding:.55rem .9rem;text-decoration:none}" +
    ".topo-arcano.tem-viva{display:block;text-align:center}.topo-arcano.tem-viva .romano,.topo-arcano.tem-viva h1,.topo-arcano.tem-viva .nome-en{text-align:center}" +
    ".topo-arcano.tem-viva .chaves{justify-content:center}.topo-arcano.tem-viva .essencia{text-align:center}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function liga(v) {
    var q = v.parentNode, b = q.querySelector(".tv-som");
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting) { if (!v.getAttribute("src")) v.src = v.dataset.src; var p = v.play(); if (p && p.catch) p.catch(function () {}); }
          else if (v.muted) v.pause();
        });
      }, {threshold: .35}).observe(v);
    } else { v.src = v.dataset.src; }
    if (b) b.addEventListener("click", function () {
      if (!v.getAttribute("src")) v.src = v.dataset.src;
      if (v.muted) { v.muted = false; v.currentTime = 0; v.play(); b.textContent = "🔇 Silenciar"; }
      else { v.muted = true; b.textContent = "🔊 Ouvir a carta"; }
    });
  }
  function tudo() { document.querySelectorAll("video.tv-v").forEach(liga); }
  window.tarotVivoLiga = liga;
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", tudo); else tudo();
})();
