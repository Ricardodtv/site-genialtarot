/* wa-origem.js — 30/11/2026, ponto 5 da análise do imacursos (pedido dele: «faz todos os pontos»).
   Todos os botões de WhatsApp do site levam no fim da mensagem um código de ORIGEM, para se saber no WhatsApp
   de que parte do site a pessoa veio: «(ref. REZAS · GT·0437)».
   · Não mexe nas páginas: apanha o clique em qualquer ligação wa.me / api.whatsapp.com (também as que os scripts
     criam depois, como a bolinha «Tire as suas Dúvidas» e os botões da loja) e acrescenta o código ao texto.
   · O código tem duas partes: a SECÇÃO (tabela abaixo) e o código fixo da página (codigos-paginas.json, o mesmo
     do id-pagina.js). Sem número de página, fica só a secção.
   · Carregado pelo vivo.js em todas as páginas. */
(function () {
  if (window.__waOrigem) return; window.__waOrigem = 1;
  var p = location.pathname.replace(/^\/+/, "").replace(/\.html$/, "").replace(/\/index$/, "").replace(/\/+$/, "");
  if (p === "index") p = "";
  // a 1.ª regra que bater ganha — da mais específica para a mais geral
  var SECOES = [
    [/^horoscopo-semana|^horoscopo-semanal/, "SEMANAL"],
    [/^horoscopo-de-amanha/, "AMANHA"],
    [/^horoscopo-dia|^horoscopo-do-dia|^horoscopo-de-hoje/, "DIARIO"],
    [/^(reza|oracao|responso|talhar|benzimento|rezas)|^anjo-da-guarda$/, "REZAS"],
    [/^(loja|pagar|promo|leia-o-tarot-sem-decorar|pack|mapa-|o-seu-2027|baralho)/, "LOJA"],
    [/^(curso|cursos|assinatura)/, "CURSOS"],
    [/^(consulta|tarot-|tarologo|aconselhamento)/, "CONSULTAS"],
    [/^(signo|signos|ascendente|compatibilidade|casa-)/, "SIGNOS"],
    [/^(carta-|cartas|arcano|tiragem)/, "CARTAS"],
    [/^(revista|noticias)/, "REVISTA"],
    [/^comunidade/, "COMUNIDADE"],
    [/^$/, "INICIO"]
  ];
  var sec = "SITE";
  for (var i = 0; i < SECOES.length; i++) if (SECOES[i][0].test(p)) { sec = SECOES[i][1]; break; }
  var ref = sec;
  try {
    fetch("/codigos-paginas.json").then(function (r) { return r.json(); }).then(function (R) {
      var n = R[p]; if (n) ref = sec + " · GT·" + ("000" + n).slice(-4);
    }).catch(function () {});
  } catch (e) {}

  function marca(a) {
    try {
      var u = new URL(a.href, location.href);
      if (!/(^|\.)wa\.me$|api\.whatsapp\.com$/.test(u.hostname)) return;
      // só as mensagens PARA O MESTRE; as de partilhar com amigos (wa.me/?text=…) ficam como estão
      if (/wa\.me$/.test(u.hostname) ? !/\d{6,}/.test(u.pathname) : !u.searchParams.get("phone")) return;
      var t = u.searchParams.get("text") || "Olá Mestre Alberto.";
      if (/\(ref\. [^)]*\)\s*$/.test(t)) return;   // já marcado (clique repetido)
      u.searchParams.delete("text");
      var resto = u.searchParams.toString();   // codificado à mão: %20 nos espaços (o «+» do URLSearchParams pode não virar espaço)
      a.href = u.origin + u.pathname + "?" + (resto ? resto + "&" : "") + "text=" + encodeURIComponent(t + "\n\n(ref. " + ref + ")") + u.hash;
    } catch (e) { /* nunca estragar o botão */ }
  }
  // na fase de captura, antes de o navegador seguir a ligação; o «auxclick» cobre o botão do meio
  ["click", "auxclick", "contextmenu"].forEach(function (ev) {
    document.addEventListener(ev, function (e) {
      var a = e.target && e.target.closest && e.target.closest('a[href*="wa.me/"], a[href*="api.whatsapp.com/"]');
      if (a) marca(a);
    }, true);
  });
})();
