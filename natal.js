/* natal.js — 20/12/2026, pedido dele: «quero que dês um toque de Natal ao site até dia 31/12 à meia-noite, depois volta ao normal;
   coloca algo natalício e alusivo».
   · Fio de luzes no cimo da página, neve suave a cair e, antes do rodapé, os votos de Boas Festas ao Jardim de Almas com a assinatura dele.
   · Não muda títulos, textos nem a disposição da página (nada empurra o conteúdo; luzes e neve por cima e sem apanhar toques).
   · Fim: 01/01/2027 00:00 em Lisboa (= UTC em Janeiro). Depois disto não faz nada e o site fica como antes, sozinho.
   · Carregado pelo destaque.js (que o vivo.js carrega em todas as páginas). Fora do consultório, da app e do pagamento.
   · 21/12 (ele: «enfeites de Natal na página da rádio também, mais expressivos e com o término na mesma data»): a /radio leva ainda
     grinalda de pinheiro com bolas por cima da fotografia, gorro no logótipo, azevinho nos cantos do cartão, «Natal na Rádio Genial»,
     mais neve com flocos e os votos da equipa. A fotografia não se altera: tudo fica à volta dela. (radio.html carrega este ficheiro.)
   · Ver fora de data: ?natal=ver */
(function () {
  if (window.__natal) return; window.__natal = 1;
  var FIM = Date.parse("2027-01-01T00:00:00Z"), ver = /[?&]natal=ver/.test(location.search);
  if (!ver && Date.now() >= FIM) return;
  if (/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) return;
  var RADIO = /^\/radio(\.html|\/)?$/.test(location.pathname);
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
    ".gtn-grin{position:relative;z-index:3;height:74px;margin:0 -8px -30px;pointer-events:none}.gtn-grin svg{display:block;width:100%;height:100%;overflow:visible;filter:drop-shadow(0 4px 6px rgba(0,0,0,.45))}" +
    ".gtn-grin .z{animation:gtnPisca 2s infinite ease-in-out}.gtn-grin .z:nth-of-type(2n){animation-delay:.7s}.gtn-grin .z:nth-of-type(3n){animation-delay:1.3s}" +
    ".gtn-lg{position:relative;width:min(220px,60%);margin:0 auto 1rem}.gtn-lg>img{width:100%!important;margin:0!important}.gtn-lg svg{position:absolute;width:62%;left:-13%;top:-19%;transform:rotate(-20deg);filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))}" +
    ".gtn-fita{display:inline-block;margin:.2rem auto 1rem;padding:.45rem 1.3rem;border-radius:999px;background:linear-gradient(#d8202f,#8f0f1c);border:2px solid #f3d58e;color:#fff6e3;font-weight:800;box-shadow:0 0 22px rgba(255,80,90,.5)}" +
    ".gtn-azv{position:absolute;width:84px;height:62px;top:-20px;z-index:2;pointer-events:none;filter:drop-shadow(0 3px 5px rgba(0,0,0,.5))}.gtn-azv.e{left:-14px;transform:rotate(-24deg)}.gtn-azv.d{right:-14px;transform:rotate(24deg) scaleX(-1)}" +
    "@media (max-width:640px){.gtn-grin{height:56px;margin-bottom:-20px}.gtn-azv{width:62px;height:46px;top:-15px}.gtn-azv.e{left:-9px}.gtn-azv.d{right:-9px}}" +
    "@media (prefers-reduced-motion: reduce){.gtn-luzes .l,.gtn-grin .z{animation:none}}";
  document.head.appendChild(css);
  // só na página da rádio
  function enfeita() {
    var f = document.querySelector("main .ent-r"), ap = document.getElementById("ap"), lg = document.querySelector("main .lg-r"), i, x, y;
    if (f) {   // grinalda: três ondas de pinheiro, bolas e luzes; fica por cima da moldura, longe das caras
      var W = Math.max(320, f.clientWidth + 16), H = W < 640 ? 56 : 74, ondas = W < 640 ? 3 : 6, amp = W < 640 ? 13 : 20, s = "", b = "";
      var alt = function (x) { return 10 + amp * Math.abs(Math.sin(Math.PI * x * ondas / W)); };
      for (var c = 0; c < 3; c++) for (x = 4; x < W - 2; x += 5) for (i = 0; i < 2; i++) {
        var a = (Math.random() * 2.6 + .27) * (Math.random() < .3 ? -1 : 1), k = (W < 640 ? 9 : 13) * (.7 + Math.random() * .6); y = alt(x);
        s += '<path d="M' + x + " " + y.toFixed(1) + "l" + (Math.cos(a) * k).toFixed(1) + " " + (Math.sin(a) * k).toFixed(1) + '" stroke="' + ["#0f4a24", "#1b6b36", "#2f8f4c"][c] + '"/>';
      }
      var cor = [["#ff6b6b", "#a30f1d"], ["#ffe9a8", "#c78a1e"], ["#c99bff", "#5b1fa8"]], R = W < 640 ? 6 : 9, d = "";
      for (i = 0; i < 3; i++) d += '<radialGradient id="gtnb' + i + '" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="' + cor[i][0] + '"/><stop offset="1" stop-color="' + cor[i][1] + '"/></radialGradient>';
      for (i = 0; i < ondas; i++) { x = W * (i + .5) / ondas; y = alt(x) + R + 3; b += '<path d="M' + x + " " + (y - R - 5) + 'v5" stroke="#f3d58e" stroke-width="1.5"/><circle cx="' + x + '" cy="' + y + '" r="' + R + '" fill="url(#gtnb' + i % 3 + ')"/>'; }
      for (i = 0; i <= ondas; i++) { x = Math.min(W - 14, Math.max(14, W * i / ondas)); b += '<g transform="translate(' + x + ' 11)"><path d="M0 0C-16-13-18 9 0 1C18 9 16-13 0 0M-1 1l-7 15 5-2zM1 1l7 15-5-2z" fill="#d8202f" stroke="#8f0f1c"/><circle r="3.6" cy="1" fill="#f3d58e"/></g>'; }
      for (x = 16; x < W - 10; x += W < 640 ? 19 : 27) b += '<circle class="z" cx="' + x + '" cy="' + (alt(x) + 3).toFixed(1) + '" r="2.6" fill="' + ["#fff3b0", "#ff8080", "#8fe3ff", "#ffd34d"][Math.round(x) % 4] + '"/>';
      var g = document.createElement("div"); g.className = "gtn-grin"; g.setAttribute("aria-hidden", "true");
      g.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" preserveAspectRatio="none"><defs>' + d + '</defs><g stroke-width="2" stroke-linecap="round">' + s + "</g>" + b + "</svg>";
      f.parentNode.insertBefore(g, f);
    }
    if (lg) {   // gorro no logótipo (é um desenho, não uma pessoa)
      var h = document.createElement("div"); h.className = "gtn-lg"; lg.parentNode.insertBefore(h, lg); h.appendChild(lg);
      h.insertAdjacentHTML("beforeend", '<svg viewBox="0 0 120 84" aria-hidden="true"><path d="M20 62C26 26 58 2 84 14c14 6 22 20 24 34-8-8-16-10-22-8 6 8 10 16 12 24z" fill="#d8202f"/><path d="M84 14c14 6 22 20 24 34-8-8-16-10-22-8-2-10-4-18-2-26z" fill="#a81320"/><rect x="10" y="56" width="98" height="20" rx="10" fill="#fff"/><circle cx="108" cy="50" r="10" fill="#fff"/></svg>');
    }
    if (ap) {
      if (getComputedStyle(ap).position === "static") ap.style.position = "relative";
      var AZ = '<path d="M50 40C36 22 20 20 4 26c6 3 6 7 2 11 7 0 9 4 7 9 13 5 27 3 37-6zM50 40C64 22 80 20 96 26c-6 3-6 7-2 11-7 0-9 4-7 9-13 5-27 3-37-6z" fill="#1f7a3d" stroke="#0f4a24" stroke-width="2"/><path d="M12 32l34 7M88 32l-34 7" stroke="#0f4a24" stroke-width="1.5"/><circle cx="44" cy="42" r="8" fill="#e02b3a"/><circle cx="57" cy="42" r="8" fill="#c81a29"/><circle cx="50" cy="52" r="8" fill="#f04352"/><circle cx="42" cy="39" r="2" fill="#fff"/><circle cx="55" cy="39" r="2" fill="#fff"/>';
      ["e", "d"].forEach(function (l) { ap.insertAdjacentHTML("beforeend", '<svg class="gtn-azv ' + l + '" viewBox="0 0 100 66" aria-hidden="true">' + AZ + "</svg>"); });
      var h1 = ap.querySelector("h1"); if (h1 && h1.nextElementSibling) h1.nextElementSibling.insertAdjacentHTML("afterend", '<div class="gtn-fita">🎄 Natal na Rádio Genial 🎄</div>');
    }
  }
  function poe() {
    if (!document.body || document.querySelector(".gtn-luzes")) return;
    // o fio de luzes
    var cores = ["#ff4d4d", "#ffd34d", "#4dd27a", "#4db8ff", "#ff8ad8"], n = Math.max(12, Math.round(innerWidth / 42)), s = "";
    for (var i = 0; i < n; i++) { var x = (i + .5) * 1000 / n, y = 9 + 5 * Math.sin(i * 1.3); s += '<circle class="l" cx="' + x.toFixed(1) + '" cy="' + (y + 7).toFixed(1) + '" r="5" fill="' + cores[i % 5] + '"/>'; }
    var l = document.createElement("div"); l.className = "gtn-luzes"; l.setAttribute("aria-hidden", "true");
    l.innerHTML = '<svg viewBox="0 0 1000 26" preserveAspectRatio="none"><path d="M0 6 Q 62 22 125 6 T 250 6 T 375 6 T 500 6 T 625 6 T 750 6 T 875 6 T 1000 6" fill="none" stroke="#2f5d34" stroke-width="2"/>' + s + "</svg>";
    document.body.appendChild(l);
    // os votos, antes do rodapé
    if (RADIO) enfeita();
    var r = document.querySelector("footer") || (RADIO && document.querySelector(".gt-casa"));
    if (r && !document.querySelector(".gtn-votos")) {
      var v = document.createElement("section"); v.className = "gtn-votos"; v.setAttribute("aria-label", "Boas Festas");
      v.innerHTML = '<div class="s" aria-hidden="true">🎄✨</div><h2>Feliz Natal, meu querido Jardim de Almas</h2>' +
        "<p>Que esta quadra lhe traga paz no coração, saúde em casa e luz para os caminhos de 2027.</p>" +
        "<p>Obrigado por estar deste lado. Um abraço de Boas Festas.</p>" +
        '<img src="/assinatura-mestre-480.png" alt="Mestre Alberto" loading="lazy" width="210" height="70">';
      if (RADIO) { v.querySelector("h2").textContent = "Um Natal com boa companhia"; v.querySelectorAll("p")[0].textContent = "A Bárbara, a Joana, a Ingrid, a Marta e o Mestre Alberto desejam-lhe um Feliz Natal, com a casa cheia de paz."; v.querySelectorAll("p")[1].textContent = "Ligue a rádio, ponha a mesa e deixe-se ficar connosco."; }
      r.parentNode.insertBefore(v, r);
    }
    if (calmo) return;
    // a neve: pouca, leve, pára com o separador escondido
    var c = document.createElement("canvas"); c.className = "gtn-neve"; c.setAttribute("aria-hidden", "true"); document.body.appendChild(c);
    var g = c.getContext("2d"), W, H, F = [], N = (innerWidth < 700 ? 28 : 55) * (RADIO ? 1.6 : 1), dpr = Math.min(2, devicePixelRatio || 1);
    function tam() { W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; c.style.width = W + "px"; c.style.height = H + "px"; g.setTransform(dpr, 0, 0, dpr, 0, 0); }
    tam(); addEventListener("resize", tam);
    for (var k = 0; k < N; k++) F.push({ x: Math.random() * W, y: Math.random() * H, r: 1 + Math.random() * 2.4, v: .35 + Math.random() * .8, o: Math.random() * 6.28 });
    function passo() {
      if (!document.hidden) {
        g.clearRect(0, 0, W, H); g.fillStyle = "rgba(255,255,255,.85)";
        for (var i = 0; i < F.length; i++) { var f = F[i]; f.y += f.v; f.o += .012; f.x += Math.sin(f.o) * .35; if (f.y > H + 4) { f.y = -4; f.x = Math.random() * W; } if (RADIO && i % 5 === 0) { g.font = 12 + f.r * 5 + "px serif"; g.fillText("❄", f.x, f.y); } else { g.beginPath(); g.arc(f.x, f.y, f.r, 0, 6.283); g.fill(); } }
      }
      if (ver || Date.now() < FIM) requestAnimationFrame(passo); else { c.remove(); }
    }
    requestAnimationFrame(passo);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poe); else poe();
})();
