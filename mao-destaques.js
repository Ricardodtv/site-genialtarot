/* 19/12/2026 (ele): uma mãozinha a deslizar por cima dos «Em destaque», para se perceber que a fila anda para o lado. Mexe a fila com ela; pára para sempre assim que a pessoa desliza (ou toca) na fila. */
(function () {
  var h = [].slice.call(document.querySelectorAll(".ptl h2")).filter(function (x) { return /Em destaque/.test(x.textContent); })[0], f = h && h.parentNode.querySelector(".ptl-fila");
  if (!f || !("IntersectionObserver" in window)) return;
  try { if (localStorage.getItem("gt_deslizou")) return; } catch (e) {}
  var calmo = matchMedia("(prefers-reduced-motion:reduce)").matches, s = h.parentNode, m, fim = false, voltas = 0, raf, rel;
  function monta() {
    var st = document.createElement("style");
    st.textContent = ".mao-dst{position:absolute;z-index:6;width:74px;height:74px;pointer-events:none;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 6px 10px rgba(0,0,0,.55))}.mao-dst svg{width:100%;height:100%;display:block}.mao-dst::before{content:'';position:absolute;left:8px;top:-8px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle,rgba(255,226,160,.85),rgba(242,201,107,.35) 45%,transparent 70%);transform:scale(var(--t,0));opacity:var(--t,0)}";
    document.head.appendChild(st); if (getComputedStyle(s).position == "static") s.style.position = "relative";
    m = document.createElement("div"); m.className = "mao-dst"; m.setAttribute("aria-hidden", "true");
    m.innerHTML = '<svg viewBox="0 0 64 64"><defs><linearGradient id="md-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#ffdf9c"/></linearGradient></defs><path d="M20 11.5c0-3 2.2-5.2 5-5.2s5 2.2 5 5.2v15.2c.8-1.500 2.300-2.400 4.100-2.400 2.500 0 4.300 1.500 4.800 3.700.9-.9 2.100-1.400 3.500-1.400 2.600 0 4.500 1.700 4.800 4.200.7-.5 1.700-.8 2.700-.8 2.800 0 4.800 2.100 4.800 5v7.600c0 9.800-6.300 16.400-16.200 16.400-7.500 0-12-2.900-15.700-9.100L13.500 34.600c-1.500-2.500-1-5.300 1.200-6.600 1.900-1.100 4-.6 5.300 1.100z" fill="url(#md-g)" stroke="#5b2c9e" stroke-width="2.400" stroke-linejoin="round"/><path d="M30 27v9M39 29v8M47.400 32v6" stroke="#5b2c9e" stroke-width="2" stroke-linecap="round" fill="none" opacity=".55"/></svg>';
    s.appendChild(m);
  }
  function para(guarda) { if (guarda) try { localStorage.setItem("gt_deslizou", "1"); } catch (e) {} if (fim) return; fim = true; cancelAnimationFrame(raf); clearTimeout(rel); if (m) { m.style.transition = "opacity .3s"; m.style.opacity = 0; } f.style.scrollSnapType = ""; }
  ["touchstart", "pointerdown", "wheel", "keydown"].forEach(function (n) { f.addEventListener(n, function () { para(true); }, { passive: true }); });
  var suave = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x); };
  function volta() {
    if (fim || voltas >= 4) return para(false); voltas++;
    var t0 = performance.now(), anda = Math.min(190, f.scrollWidth - f.clientWidth, f.clientWidth * .45), x0 = f.offsetLeft + f.clientWidth * (f.clientWidth < 700 ? .62 : .72), y0 = f.offsetTop + Math.min(f.clientHeight * .34, 74); f.style.scrollSnapType = "none";
    (function q(a) {
      if (fim) return; var t = (a - t0) / 1000, vem = suave(t / .45), prime = suave((t - .45) / .25) * (1 - suave((t - 1.75) / .25)), des = suave((t - .7) / 1.05), sai = suave((t - 1.9) / .35), rec = suave((t - 2.5) / .9);
      m.style.opacity = vem * (1 - sai); m.style.setProperty("--t", prime.toFixed(3));
      m.style.transform = "translate(" + (x0 - 28 - des * anda) + "px," + (y0 + (1 - vem) * 22 + sai * 14) + "px) scale(" + (1.08 - prime * .12) + ") rotate(" + (-8 * des) + "deg)";
      f.scrollLeft = calmo ? 0 : anda * des * (1 - rec);
      if (t < 3.5) raf = requestAnimationFrame(q); else rel = setTimeout(volta, 1500);
    })(t0);
  }
  var ob = new IntersectionObserver(function (e) { if (!e[0].isIntersecting || document.hidden) return; ob.disconnect(); if (f.scrollWidth - f.clientWidth < 40) return; monta(); m.style.left = m.style.top = "0"; if (calmo) voltas = 3; rel = setTimeout(volta, 900); }, { threshold: .6 }); ob.observe(f);
})();
