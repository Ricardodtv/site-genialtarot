/* natal.js — 20/12/2026, pedido dele: «quero que dês um toque de Natal ao site até dia 31/12 à meia-noite, depois volta ao normal;
   coloca algo natalício e alusivo».
   · Fio de luzes no cimo da página, neve suave a cair e, antes do rodapé, os votos de Boas Festas ao Jardim de Almas com a assinatura dele.
   · Não muda títulos, textos nem a disposição da página (nada empurra o conteúdo; luzes e neve por cima e sem apanhar toques).
   · Fim: 01/01/2027 00:00 em Lisboa (= UTC em Janeiro). Depois disto não faz nada e o site fica como antes, sozinho.
   · Carregado pelo destaque.js (que o vivo.js carrega em todas as páginas). Fora do consultório, da app e do pagamento.
   · Ver fora de data: ?natal=ver */
(function () {
  if (window.__natal) return; window.__natal = 1;
  var FIM = Date.parse("2027-01-01T00:00:00Z"), ver = /[?&]natal=ver/.test(location.search);
  if (!ver && Date.now() >= FIM) return;
  if (/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) return;
  var calmo = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var css = document.createElement("style");
  css.textContent =
    ".gtn-luzes{position:fixed;left:0;right:0;top:0;height:26px;pointer-events:none;z-index:2147483000;overflow:hidden}" +
    ".gtn-luzes svg{display:block;width:100%;height:26px}" +
    ".gtn-luzes .l{animation:gtnPisca 2.4s infinite ease-in-out}.gtn-luzes .l:nth-child(3n){animation-delay:.8s}.gtn-luzes .l:nth-child(3n+1){animation-delay:1.6s}" +
    "@keyframes gtnPisca{0%,100%{opacity:1}50%{opacity:.35}}" +
    ".gtn-neve{position:fixed;inset:0;pointer-events:none;z-index:2147482999}" +
    ".gtn-votos{max-width:720px;margin:2.2rem auto 1.6rem;padding:1.6rem 1.4rem 1.2rem;text-align:center;border-radius:1.2rem;" +
    "background:radial-gradient(120% 140% at 50% 0%,#3a1660 0%,#1c0a33 70%);border:1px solid #e9c46a;box-shadow:0 0 28px rgba(233,196,106,.22);color:#fff6e3;font-family:inherit}" +
    ".gtn-votos .s{font-size:2rem;line-height:1;margin-bottom:.4rem}.gtn-votos h2{font-family:Cinzel,Georgia,serif;color:#f3d58e;font-size:1.45rem;margin:.2rem 0 .6rem;letter-spacing:.02em}" +
    ".gtn-votos p{margin:.3rem 0;font-size:1.04rem;line-height:1.55}.gtn-votos img{width:210px;max-width:60%;height:auto;margin:.6rem auto 0;display:block;filter:invert(1) sepia(1) saturate(2.6) hue-rotate(-8deg) brightness(1.05)}" +
    "@media (prefers-reduced-motion: reduce){.gtn-luzes .l{animation:none}}";
  document.head.appendChild(css);
  function poe() {
    if (!document.body || document.querySelector(".gtn-luzes")) return;
    // o fio de luzes
    var cores = ["#ff4d4d", "#ffd34d", "#4dd27a", "#4db8ff", "#ff8ad8"], n = Math.max(12, Math.round(innerWidth / 42)), s = "";
    for (var i = 0; i < n; i++) { var x = (i + .5) * 1000 / n, y = 9 + 5 * Math.sin(i * 1.3); s += '<circle class="l" cx="' + x.toFixed(1) + '" cy="' + (y + 7).toFixed(1) + '" r="5" fill="' + cores[i % 5] + '"/>'; }
    var l = document.createElement("div"); l.className = "gtn-luzes"; l.setAttribute("aria-hidden", "true");
    l.innerHTML = '<svg viewBox="0 0 1000 26" preserveAspectRatio="none"><path d="M0 6 Q 62 22 125 6 T 250 6 T 375 6 T 500 6 T 625 6 T 750 6 T 875 6 T 1000 6" fill="none" stroke="#2f5d34" stroke-width="2"/>' + s + "</svg>";
    document.body.appendChild(l);
    // os votos, antes do rodapé
    var r = document.querySelector("footer");
    if (r && !document.querySelector(".gtn-votos")) {
      var v = document.createElement("section"); v.className = "gtn-votos"; v.setAttribute("aria-label", "Boas Festas");
      v.innerHTML = '<div class="s" aria-hidden="true">🎄✨</div><h2>Feliz Natal, meu querido Jardim de Almas</h2>' +
        "<p>Que esta quadra lhe traga paz no coração, saúde em casa e luz para os caminhos de 2027.</p>" +
        "<p>Obrigado por estar deste lado. Um abraço de Boas Festas.</p>" +
        '<img src="/assinatura-mestre-480.png" alt="Mestre Alberto" loading="lazy" width="210" height="70">';
      r.parentNode.insertBefore(v, r);
    }
    if (calmo) return;
    // a neve: pouca, leve, pára com o separador escondido
    var c = document.createElement("canvas"); c.className = "gtn-neve"; c.setAttribute("aria-hidden", "true"); document.body.appendChild(c);
    var g = c.getContext("2d"), W, H, F = [], N = innerWidth < 700 ? 28 : 55, dpr = Math.min(2, devicePixelRatio || 1);
    function tam() { W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; c.style.width = W + "px"; c.style.height = H + "px"; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
    tam(); addEventListener("resize", tam);
    for (var k = 0; k < N; k++) F.push({ x: Math.random() * W, y: Math.random() * H, r: 1 + Math.random() * 2.4, v: .35 + Math.random() * .8, o: Math.random() * 6.28 });
    function passo() {
      if (!document.hidden) {
        g.clearRect(0, 0, W, H); g.fillStyle = "rgba(255,255,255,.85)";
        for (var i = 0; i < F.length; i++) { var f = F[i]; f.y += f.v; f.o += .012; f.x += Math.sin(f.o) * .35; if (f.y > H + 4) { f.y = -4; f.x = Math.random() * W; } g.beginPath(); g.arc(f.x, f.y, f.r, 0, 6.283); g.fill(); }
      }
      if (ver || Date.now() < FIM) requestAnimationFrame(passo); else { c.remove(); }
    }
    requestAnimationFrame(passo);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poe); else poe();
})();
