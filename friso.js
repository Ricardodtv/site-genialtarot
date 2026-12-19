/* friso.js — 18/12/2026, pedido dele: a caixa de correio («Discos pedidos») e a etiqueta da Loja Online saem das margens, onde tapavam a página,
   e passam a uma faixa em baixo com botões no estilo da faixa de cima: rádio, Discos pedidos, Loja Online e WhatsApp direto.
   No telemóvel a faixa de cima (menu.js) fica SEMPRE à vista, e o radinho também, mesmo com o cartão da rádio no ecrã (ele, 18/12 à tarde).
   19/12 (ele): no telemóvel o WhatsApp é o círculo com a foto dele, a pulsar, à direita da faixa (duvidas-wa.js); o botão «WhatsApp» só aparece se esse ficheiro faltar.
   No computador os dois botões ficam ao lado da bola do WhatsApp, sem faixa. Carregado pelo menu.js. */
(function () {
  if (window.__friso) return; window.__friso = 1;
  var P = location.pathname.replace(/\.html$/, "").replace(/\/$/, "") || "/", H = document.documentElement;
  if (/^\/(consultorio|o-teu-ceu|pagar|30-dias|gerar-pix|tarot-a-mesa)(\/|-sala|-autorizacao|$)/.test(P)) return;
  var WA = "https://wa.me/351914920427?text=" + encodeURIComponent("Olá Mestre Alberto, tenho uma dúvida."), B = [];
  if (P !== "/discos-pedidos") B.push('<a class="fr-d" href="/discos-pedidos" aria-label="Discos pedidos da Rádio Genial: deixe o seu pedido ao Universo ou escreva ao Mestre Alberto"><img src="/correio-radio.webp" alt="" width="208" height="312"><span>Discos <b>pedidos</b></span></a>');
  if (P !== "/loja") B.push('<a class="fr-l" href="/ir-loja" aria-label="Loja Online"><img src="/saco-loja.webp" alt="" width="158" height="176"><span>Loja <b>Online</b></span></a>');
  B.push('<a class="fr-w" href="' + WA + '" target="_blank" rel="noopener" aria-label="Falar com o Mestre Alberto pelo WhatsApp"><img src="/mestre-wa-v2.jpg" alt="" width="62" height="62"><span>Whats<b>App</b></span></a>');
  var css = document.createElement("style");
  css.textContent =
    "html.friso-on #gt-correio,html.friso-on #loja-etq,html.friso-on .gtm-lojaf,html.friso-on .dst-etq[aria-label*='Loja']{display:none!important}" +
    "#friso{position:fixed;right:92px;bottom:22px;z-index:8990;display:flex;gap:10px;font-family:Inter,system-ui,sans-serif}" +
    "#friso a{display:flex;align-items:center;justify-content:center;gap:6px;height:48px;padding:0 15px 0 10px;border-radius:999px;box-sizing:border-box;text-decoration:none;font:800 14px/1.08 Inter,system-ui,sans-serif;color:#fff;text-shadow:0 1px 1px #0006;box-shadow:0 0 0 1px #0006,0 4px 14px rgba(0,0,0,.45),inset 0 1px 0 #fff6}" +
    "#friso span,#friso b{display:block}#friso b{font-weight:800;color:#ffe9a8}" +
    "#friso .fr-d{background:linear-gradient(135deg,#a06bf0,#6427b5 50%,#350c70);border:1px solid #e4ccff}" +
    "#friso .fr-l{background:linear-gradient(135deg,#ff8ac6,#d62c8c 50%,#8a1060);border:1px solid #ffd3ea}" +
    "#friso .fr-w{display:none;background:linear-gradient(135deg,#5ef0a0,#1fb45c 50%,#0b7a3a);border:1px solid #c8ffdc}" +
    "#friso img{display:block;flex:none;width:auto;height:38px}#friso .fr-w img{width:34px;height:34px;border-radius:50%;border:1.5px solid #fff;box-sizing:border-box}" +
    "#friso a:active{transform:translateY(2px)}#friso a:focus-visible{outline:3px solid #fff;outline-offset:2px}" +
    /* o balão «Tire as suas Dúvidas» sobe, para não tapar os botões */
    "html.friso-on #duvidas-wa .dwa-balao{position:absolute;right:0;bottom:78px;width:170px;box-sizing:border-box}html.friso-on #duvidas-wa .dwa-balao:after{right:22px;top:auto;bottom:-9px;margin:0;border:7px solid transparent;border-top-color:#f3c64a;border-bottom:0}" +
    "@media(max-width:760px){html.friso-on body{padding-bottom:calc(70px + env(safe-area-inset-bottom))!important}" +
    "#friso{left:0;right:0;bottom:0;gap:6px;padding:7px 8px calc(7px + env(safe-area-inset-bottom)) 66px;background:#160b2bf7;border-top:1px solid #f2c96b73;box-shadow:0 -6px 20px #0008}" +
    "#friso a{flex:1 1 auto;min-width:0;padding:0 8px 0 5px;gap:4px;font-size:13px}#friso .fr-w{display:flex}" +
    "html.friso-on .gtr.gtr-y,html.friso-on .gtr.gtr-x{opacity:1;visibility:visible;pointer-events:auto}html.friso-on .gtr{left:4px;bottom:calc(5px + env(safe-area-inset-bottom))}html.dwa-ok #friso{padding-right:78px}html.dwa-ok #friso .fr-w{display:none}html.friso-on #duvidas-wa{right:9px;bottom:calc(7px + env(safe-area-inset-bottom))}" +
    "html.gtm-preso{scroll-padding-top:66px}html.gtm-preso .gtm-barra{position:fixed;top:0;left:0;right:0}html.gtm-preso #gtc-btn{position:fixed!important}}@media(min-width:385px) and (max-width:560px){html.gtm-preso #gtc-btn{top:8px!important;right:100px!important}}" +   // a conta nunca por cima da lupa, nem enquanto a página arranca
    "@media(max-width:385px){#friso{gap:4px;padding-left:60px;padding-right:5px}#friso a{font-size:11.5px;gap:3px;padding:0 6px 0 3px}#friso img{height:31px}#friso .fr-w img{width:28px;height:28px}}" +
    "body.leitura #friso{display:none}html.friso-radio #friso{padding-left:8px}@media(max-width:385px){html.dwa-ok #friso{padding-right:72px}html.friso-on #duvidas-wa .dwa-bola{width:56px;height:56px}}@media print{#friso{display:none}}";
  document.head.appendChild(css);
  var d = document.createElement("nav"); d.id = "friso"; d.setAttribute("aria-label", "Atalhos"); d.innerHTML = B.join("");
  function prende() {
    var b = document.querySelector(".gtm-barra"); if (!b || document.querySelector(".bf-faixa") || !matchMedia("(max-width:760px)").matches) return;
    var v = document.createElement("div"); v.setAttribute("aria-hidden", "true"); v.style.height = b.offsetHeight + "px"; b.parentNode.insertBefore(v, b);   // guarda o lugar, para a página não saltar
    H.classList.add("gtm-preso");
  }
  function por() { document.body.appendChild(d); H.classList.add("friso-on"); if (P === "/radio") H.classList.add("friso-radio"); prende(); }
  if (document.body) por(); else document.addEventListener("DOMContentLoaded", por);
})();
