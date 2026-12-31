/* vivo.js — 31/10/2026, pedido dele: saber quem está no site agora e poder falar com essa pessoa.
   Diz «estou aqui» ao worker de 10 em 10 s (só com a página à vista). Não mostra nada até o Mestre Alberto
   abrir uma conversa no painel dele; aí aparece o chat, com a foto dele, como na aplicação. */
(function () {
  if (window.__vivo) return; window.__vivo = 1;
  // 31/12/2026 (ele): página FOCADA na compra (promo.html põe window.GT_FOCO): sem menu, rádio, discos, loja, WhatsApp nem «Entrar»; só conta a visita
  var FOCO = !!window.GT_FOCO;
  // 30/12/2026 (vídeo dele, Fold: o painel «Jardim de Almas» apagava-se e voltava em /horoscopo-chines): a luz a rodar por trás do painel
  // (destaque-casa.py, .gc-cx::before) media 1,8× o painel, ~3400×5300 px, e redesenhava-se sem parar. Fica a mesma luz dourada, parada e do tamanho do painel.
  var gtl = document.createElement("style"); gtl.textContent = ".gt-casa .gc-cx::before{animation:none!important;inset:0!important;background:radial-gradient(60% 45% at 78% 12%,rgba(242,201,107,.14),transparent 70%)!important}"; document.head.appendChild(gtl);
  // 05/11/2026: o botão «Entrar» em todas as páginas. O vivo.js já está em todas (757, menos a app), incluindo as que os geradores
  // ainda vão criar; por isso carrega-se daqui, sem tocar em cada ficheiro. Fora do consultório, da app e do pagamento.
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) { var gtc = document.createElement("script"); gtc.src = "/conta.js"; gtc.async = true; document.head.appendChild(gtc); }
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) { var gts = document.createElement("script"); gts.src = "/signos-imagem.js"; gts.async = true; document.head.appendChild(gts); }   // 06/11 (ele): imagem do signo em vez do símbolo, em todo o site
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar)(\/|\.html|-sala|$)/.test(location.pathname)) { var gbf = document.createElement("script"); gbf.src = "/black-friday.js"; gbf.async = false; document.head.appendChild(gbf); var g13 = document.createElement("script"); g13.src = "/destaque.js"; g13.async = false; document.head.appendChild(g13); }   // 13/11 (ele): os destaques do site (destaque.js; o 1.º é a sexta-feira 13: véspera e dia), 8 s ao abrir cada página
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar|pesquisa)(\/|\.html|-sala|$)/.test(location.pathname) && document.querySelector(".topo .backlink, .voltar-barra .voltar, a.voltar")) { var gtp = document.createElement("script"); gtp.src = "/pesquisa-topo.js"; gtp.async = true; document.head.appendChild(gtp); }   // 16/11 (ele): «Pesquisar» no topo, ao lado do «genialtarot.com» (pesquisa-topo.js)
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar|gerar-pix|radio)(\/|\.html|-sala|-pix|$)/.test(location.pathname)) { var grd = document.createElement("script"); grd.src = "/radio-botao.js?v=27"; grd.async = true; document.head.appendChild(grd); }   // 16/12/2026 (ele): Rádio Privada, botão 3D em todo o site (radio-botao.js)
  // 29/11/2026, pedido dele: código discreto «GT·0417» no fundo + caminho «Início › …» no topo, em todas as páginas (id-pagina.js)
  if (!FOCO) { var gid = document.createElement("script"); gid.src = "/id-pagina.js?v=3"; gid.async = true; document.head.appendChild(gid); }
  // 27/11/2026, pedido dele (maquete aprovada no Telegram): o MENU ÚNICO em todas as páginas — menu.js (fora do início, consultório, app e pagamento, decide lá dentro)
  if (!FOCO) { var gtm = document.createElement("script"); gtm.src = "/menu.js"; gtm.async = false; document.head.appendChild(gtm); }
  // 16/11/2026, pedido dele: a chamada «Tire as suas Dúvidas» (WhatsApp) em todas as páginas, menos consultório, app e pagamento.
  // 30/11/2026 (ponto 5 da análise imacursos): código de origem «(ref. SECÇÃO · GT·NNNN)» em todas as mensagens de WhatsApp para o Mestre
  { var gwo = document.createElement("script"); gwo.src = "/wa-origem.js"; gwo.async = true; document.head.appendChild(gwo); }
  if (!/^\/(consultorio|o-teu-ceu|pagar|gerar-pix)(\/|\.html|-sala|-pix|$)/.test(location.pathname)) { var gea = document.createElement("script"); gea.src = "/email-aviso.js"; gea.async = true; document.head.appendChild(gea); }   // 19/12: o email que deixou não existe
  if (!FOCO && !/^\/(consultorio|o-teu-ceu|pagar|gerar-pix)(\/|\.html|-sala|-pix|$)/.test(location.pathname)) { var gdw = document.createElement("script"); gdw.src = "/duvidas-wa.js"; gdw.async = true; document.head.appendChild(gdw); }
  var A = "/api/vivo", sid;
  // 17/11/2026 (ele: «contar visitas só a partir de um número de segundos aceitável»): medir AO MILISSEGUNDO o tempo com a
  // página à vista, se a pessoa mexeu (toque, clique, tecla, roda) e até onde desceu. Vai em cada «olá» (o que se juntou
  // desde o último envio) e num último sinal quando a página se esconde ou fecha (sendBeacon, que sobrevive ao fecho).
  var mVista = 0, mDesde = document.visibilityState === "visible" ? Date.now() : 0, mMexeu = false, mRolou = 0;
  function mAcumula() { if (mDesde && !window.GTRcasca) mVista += Date.now() - mDesde; mDesde = document.visibilityState === "visible" ? Date.now() : 0; }
  function mTira() { mAcumula(); var o = { ms: mVista, mexeu: mMexeu, rolou: mRolou }; mVista = 0; return o; }
  ["pointerdown", "touchstart", "keydown", "wheel"].forEach(function (ev) { addEventListener(ev, function () { mMexeu = true; }, { passive: true }); });
  addEventListener("scroll", function () {
    var h = document.documentElement.scrollHeight - innerHeight;
    if (h > 0) mRolou = Math.max(mRolou, Math.min(100, Math.round(scrollY / h * 100)));
  }, { passive: true });
  function mSai() {
    if (!sid || window.GTRcasca) return; var o = mTira(); o.sid = sid; o.pagina = location.pathname;
    try { navigator.sendBeacon(A + "/sai", new Blob([JSON.stringify(o)], { type: "application/json" })); } catch (e) {}
  }
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") mDesde = Date.now(); else mSai(); });
  addEventListener("pagehide", mSai);
  try { sid = localStorage.getItem("gt_vivo"); } catch (e) {}
  if (!sid || !/^[a-z0-9]{12,40}$/.test(sid)) {
    sid = (Date.now().toString(36) + Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2)).replace(/[^a-z0-9]/g, "").slice(0, 32);
    try { localStorage.setItem("gt_vivo", sid); } catch (e) {}
  }
  var aberto = false, desde = 0, el = null, ctx = null, tEsc = 0;
  // 13/11/2026 O-401/O-404 (OK dele): DE ONDE VEIO, num cookie gt_o de 30 dias, para o worker o juntar a todos os formulários
  // (/notify) e aos cliques nos botões de pagamento. A ligação marcada (?de=youtube&c=fds-touro-0111) manda sempre e
  // substitui a anterior; sem marca, um site de fora (Google, ChatGPT…) só entra se ainda não houver nada guardado;
  // entrar direto não apaga nada. Só letras, números, / e - (nunca o endereço completo nem nada da pessoa).
  (function () {
    try {
      var lim = function (x, n) { return String(x || "").toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, n); };
      var q = new URLSearchParams(location.search), v = "";
      if (q.get("de")) { var m = lim(q.get("de"), 20), c = lim(q.get("c"), 40); v = m + (c ? "/" + c : ""); }
      else if (!/(?:^|;\s*)gt_o=/.test(document.cookie) && document.referrer) {
        var h = new URL(document.referrer).hostname.replace(/^www\./, "");
        if (!/genialtarot\.com$/.test(h)) v = "site/" + lim(h.replace(/\./g, "-"), 40);
      }
      if (v) document.cookie = "gt_o=" + v + "; Max-Age=2592000; Path=/; SameSite=Lax; Secure";
      // 20/11/2026 O-591: quem chega por um anúncio do Google Ads traz o código do clique (?gclid=, ou gbraid/wbraid no iPhone).
      // Guarda-se 90 dias (a janela da Google) num cookie só do site; o worker junta-o ao clique no pagamento/WhatsApp e o
      // cerebro manda-o à Google como conversão (~/ads-sm/conversoes-gt.py). Nada da pessoa: só o código do clique.
      var gk = ["gclid", "gbraid", "wbraid"].filter(function (k) { return q.get(k); })[0];
      if (gk) { var gv = String(q.get(gk)).replace(/[^A-Za-z0-9_-]/g, "").slice(0, 200);
        if (gv) document.cookie = "gt_gclid=" + gk + "." + gv + "; Max-Age=7776000; Path=/; SameSite=Lax; Secure"; }
    } catch (e) {}
  })();
  // 20/11/2026 O-591: o clique no WhatsApp só se manda quando a pessoa veio de um anúncio (conversão secundária no Google Ads).
  document.addEventListener("click", function (e) {
    try {
      if (!/(?:^|;\s*)gt_gclid=/.test(document.cookie)) return;
      var tel = e.target.closest && e.target.closest('a[href^="tel:"]');   // 26/11/2026: + o botão «Ligar» (conversão «chamada»)
      if (!tel && !(e.target.closest && e.target.closest('a[href*="wa.me/"], a[href*="api.whatsapp.com"], a[href*="whatsapp://"]'))) return;
      fetch("/api/vivo/pagar", { method: "POST", headers: { "Content-Type": "application/json" }, keepalive: true,
        body: JSON.stringify({ sid: sid, tipo: tel ? "chamada" : "whatsapp", pagina: location.pathname }) }).catch(function () {});
    } catch (x) {}
  }, true);
  // 13/11/2026 O-404: conta o clique nos botões de pagamento (myPOS e PIX). O worker junta-lhe a origem do cookie.
  document.addEventListener("click", function (e) {
    try {
      var b = e.target.closest && e.target.closest('a[href*="mypos.com"], a[href^="/pagar"], .btn-pix, .m-pix, .pix-copiar, #copiar-pix');
      if (!b) return;
      var t = /pix/i.test((b.className || "") + " " + (b.id || "")) ? "pix" : "mypos";
      fetch("/api/vivo/pagar", { method: "POST", headers: { "Content-Type": "application/json" }, keepalive: true,
        body: JSON.stringify({ sid: sid, tipo: t, pagina: location.pathname }) }).catch(function () {});
    } catch (x) {}
  }, true);
  function post(u, d) { return fetch(A + u, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(d), keepalive: true }); }
  function ola() {
    if (document.visibilityState !== "visible") return;
    var o = ""; try { o = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    // 01/11/2026: a ligação marcada (?de=youtube&c=fds-touro-0111) — diz QUE vídeo trouxe a pessoa. Guarda-se na sessão,
    // para continuar a valer nas páginas seguintes da mesma visita.
    var md = "", mc0 = "", mc = "";
    try {
      var q = new URLSearchParams(location.search);
      if (q.get("de")) sessionStorage.setItem("gt_marca", JSON.stringify([q.get("de"), q.get("c") || ""]));
      var g = JSON.parse(sessionStorage.getItem("gt_marca") || "null");
      if (g) { md = String(g[0]).slice(0, 20); mc0 = String(g[1]).slice(0, 40); mc = md + (mc0 ? "/" + mc0 : ""); }
    } catch (e) {}
    // 01/11/2026: «novo» no primeiro sinal desta página aberta — o worker conta-o como visita (as páginas novas do SEO não passam pelo contador)
    if (window.GTRcasca) return;   // 17/12: com a rádio ligada, a página à vista é a da moldura e é ela que dá sinal
    var novo = !ola.feito; ola.feito = true;
    var mm = mTira();   // 17/11: o tempo à vista desde o último envio
    post("", { sid: sid, pagina: location.pathname, titulo: document.title, origem: (mc ? "marca:" + mc : o), marca: md, c: mc0, novo: novo, ms: mm.ms, mexeu: mm.mexeu, rolou: mm.rolou }).then(function (r) { return r.json(); })
      .then(function (r) { if (r && r.aberto && !aberto) verChat(); }).catch(function () {});
  }
  // os sons (baixinhos, nunca alto): abrir = sino a subir; fechar = duas notas a descer; mensagem = «plim» curto
  function som(q) {
    try {
      ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === "suspended") ctx.resume();
      var t = ctx.currentTime, n = { abre: [[523.3, 0], [659.3, .12], [784, .24], [1046.5, .38]], fecha: [[784, 0], [523.3, .22]], msg: [[880, 0]] }[q];
      n.forEach(function (x) { var o = ctx.createOscillator(), g = ctx.createGain(), t0 = t + x[1]; o.type = "sine"; o.frequency.value = x[0];
        g.gain.setValueAtTime(.0001, t0); g.gain.exponentialRampToValueAtTime(q === "msg" ? .015 : .06, t0 + .02);
        g.gain.exponentialRampToValueAtTime(.0001, t0 + (q === "abre" ? 1.6 : q === "msg" ? .25 : 1.1)); o.connect(g).connect(ctx.destination); o.start(t0); o.stop(t0 + 1.7); });
    } catch (e) {}
  }
  ["pointerup", "touchend", "keydown"].forEach(function (x) { addEventListener(x, function () { try { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === "suspended") ctx.resume(); } catch (e) {} }, { passive: true }); });
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function montar() {
    if (el) return;
    var css = document.createElement("style");
    css.textContent = "#gt-chat{position:fixed;right:14px;bottom:14px;z-index:2147483000;width:min(360px,calc(100vw - 28px));max-height:min(520px,calc(100vh - 28px));display:none;flex-direction:column;" +
      "background:#1d0d36;color:#f7f0fb;border:1px solid rgba(242,201,107,.45);border-radius:18px;box-shadow:0 12px 40px rgba(0,0,0,.55);font:15px/1.45 system-ui,sans-serif;overflow:hidden}" +
      "#gt-chat.on{display:flex;animation:gtEntra .35s ease}@keyframes gtEntra{from{transform:translateY(20px);opacity:0}to{transform:none;opacity:1}}" +
      "#gt-chat .cab{display:flex;gap:10px;align-items:center;padding:10px 12px;background:linear-gradient(135deg,#3b1a63,#25104a);border-bottom:1px solid rgba(242,201,107,.25)}" +
      "#gt-chat .cab img{width:44px;height:44px;border-radius:50%;object-fit:cover;border:2px solid #25d366}" +
      "#gt-chat .cab b{color:#f2c96b;display:block;font-size:16px}#gt-chat .cab small{color:#25d366;font-size:12px}" +
      "#gt-chat .x{margin-left:auto;background:none;border:0;color:#a893bd;font-size:22px;cursor:pointer;padding:2px 6px}" +
      "#gt-chat .msgs{flex:1;overflow-y:auto;padding:10px;display:flex;flex-direction:column;gap:6px;min-height:160px}" +
      "#gt-chat .m{max-width:82%;padding:7px 11px;border-radius:14px;white-space:pre-wrap;word-wrap:break-word}" +
      "#gt-chat .m.mestre{align-self:flex-start;background:rgba(242,201,107,.18)}#gt-chat .m.pessoa{align-self:flex-end;background:rgba(37,211,102,.2)}" +
      "#gt-chat .m.sistema{align-self:center;background:none;color:#a893bd;font-size:12px}" +
      "#gt-chat .m time{display:block;font-size:11px;color:#a893bd;text-align:right}" +
      "#gt-chat .esc{display:none;align-self:flex-start;background:rgba(242,201,107,.18);border-radius:14px;padding:9px 12px}#gt-chat .esc.on{display:block}" +
      "#gt-chat .esc i{display:inline-block;width:7px;height:7px;margin:0 2px;border-radius:50%;background:#f2c96b;animation:gtPt 1.2s infinite}" +
      "#gt-chat .esc i:nth-child(2){animation-delay:.2s}#gt-chat .esc i:nth-child(3){animation-delay:.4s}@keyframes gtPt{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:translateY(-3px)}}" +
      "#gt-chat .emo{display:flex;flex-wrap:wrap;gap:0;padding:2px 8px}#gt-chat .emo button{background:none;border:0;font-size:20px;padding:2px 4px;cursor:pointer}" +
      "#gt-chat form{display:flex;gap:6px;padding:8px;border-top:1px solid rgba(255,255,255,.08)}" +
      "#gt-chat input{flex:1;min-width:0;padding:10px;border-radius:12px;border:1px solid rgba(242,201,107,.3);background:#140826;color:#f7f0fb;font:inherit}" +
      "#gt-chat form button{border:0;border-radius:12px;padding:0 14px;background:#25d366;color:#08331a;font-weight:700;cursor:pointer}";
    document.head.appendChild(css);
    el = document.createElement("div"); el.id = "gt-chat";
    el.innerHTML = '<div class="cab"><img src="/mestre-avatar@2x.jpg" alt="Mestre Alberto"><div><b>Mestre Alberto</b><small>● online — a falar consigo</small></div>' +
      '<button class="x" type="button" aria-label="Fechar">✕</button></div><div class="msgs"></div>' +
      '<div class="emo">' + ["😊", "🙏", "❤️", "✨", "🌙", "🥰", "😂", "🤗", "👍", "🔮", "⭐", "🍀"].map(function (x) { return "<button type=button>" + x + "</button>"; }).join("") + "</div>" +
      '<form><input placeholder="Escreva aqui…" autocomplete="off" maxlength="1000"><button>Enviar</button></form>';
    document.body.appendChild(el);
    var msgs = el.querySelector(".msgs"), inp = el.querySelector("input");
    var pts = document.createElement("div"); pts.className = "esc"; pts.innerHTML = "<i></i><i></i><i></i>"; msgs.appendChild(pts);
    el.querySelector(".x").onclick = function () { el.classList.remove("on"); aberto = false; som("fecha"); post("/fechar", { sid: sid }).catch(function () {}); };
    el.querySelector(".emo").onclick = function (e) { var b = e.target.closest("button"); if (b) { inp.value += b.textContent; inp.focus(); } };
    inp.addEventListener("input", function () { if (Date.now() - tEsc < 2000) return; tEsc = Date.now(); post("/escreve", { sid: sid }).catch(function () {}); });
    el.querySelector("form").onsubmit = function (e) { e.preventDefault(); var t = inp.value.trim(); if (!t) return; inp.value = "";
      post("/chat", { sid: sid, texto: t }).then(verChat).catch(function () {}); };
  }
  function verChat() {
    if (document.visibilityState !== "visible") return Promise.resolve();
    return fetch(A + "/chat?sid=" + sid + "&desde=" + (aberto ? desde : 0), { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (r) {
      if (r.aberto) {
        montar(); var msgs = el.querySelector(".msgs"), pts = el.querySelector(".esc");
        if (!aberto) { [].slice.call(msgs.querySelectorAll(".m")).forEach(function (x) { x.remove(); }); desde = 0; }
        var novaDele = false;
        (r.msgs || []).forEach(function (m) { if (m.id <= desde) return; desde = m.id; if (m.de === "mestre") novaDele = true;
          var d = document.createElement("div"); d.className = "m " + m.de; d.innerHTML = esc(m.texto) +
            (m.de === "sistema" ? "" : "<time>" + new Date(m.quando).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) + "</time>");
          msgs.insertBefore(d, pts); });
        pts.classList.toggle("on", !!r.escreve);
        if (!aberto) { el.classList.add("on"); som("abre"); } else if (novaDele) som("msg");
        msgs.scrollTop = 1e6;
      } else if (aberto && el) { el.classList.remove("on"); som("fecha"); }
      aberto = !!r.aberto;
    }).catch(function () {});
  }
  (function roda() { (aberto ? verChat() : Promise.resolve()).then(function () { setTimeout(roda, 2000); }); })();
  // 01/11/2026 (ele: «só pessoas reais»): só se CONFIRMA que é pessoa quando mexe na página (toque, clique, tecla,
  // roda do rato) ou a tem À VISTA 8 segundos. Os robôs que correm a página — o Google-Safety, que abriu as 12
  // ligações dos vídeos em 13 s — abrem e saem em 0 s. Só a confirmação conta nas estatísticas de pessoas.
  var confirmado = false, vista = 0;
  function confirma() {
    if (confirmado) return; confirmado = true;
    var g = null; try { g = JSON.parse(sessionStorage.getItem("gt_marca") || "null"); } catch (e) {}
    var o = ""; try { o = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
    post("", { sid: sid, pagina: location.pathname, titulo: document.title, origem: o, marca: g ? String(g[0]).slice(0, 20) : "",
               c: g ? String(g[1]).slice(0, 40) : "", confirma: true }).catch(function () {});
  }
  ["pointerdown", "touchstart", "keydown", "wheel"].forEach(function (ev) { addEventListener(ev, function () { setTimeout(confirma, 300); }, { passive: true, once: true }); });
  var tVista = setInterval(function () { if (document.visibilityState === "visible") vista++; if (vista >= 8) { clearInterval(tVista); confirma(); } }, 1000);
  // 03/11/2026 (ele: «menos pedidos ao Cloudflare, que chegue para o dia todo»): de 20 em 20 s e SÓ com a página à vista —
  // um separador esquecido aberto gastava ~9 mil pedidos por dia. O chat continua a aparecer (até 20 s depois de ele o abrir).
  ola(); setInterval(function () { if (document.visibilityState === "visible") ola(); }, 20000);
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") ola(); });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") ola(); });
})();
