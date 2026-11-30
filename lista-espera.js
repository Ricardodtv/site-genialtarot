/* lista-espera.js — 30/11/2026, análise imacursos (pontos 1 e 3), pedido dele «faz todos os pontos».
   A lista de espera da loja (baralhos esgotados, 29/11) feita para TUDO o que ainda não abriu: cursos novos e o plano
   de assinatura «Jardim de Almas». Qualquer botão com data-espera="<o quê>" abre o formulário.
   · data-planos="Mensal|Anual" (opcional) → pergunta qual prefere.
   · vai ao /notify como «lista-espera» → o cerebro cria/junta a ficha e escreve o código em «Listas de espera.jsonl»
     (fila-capturas.py). Contagem: python3 ~/listas-espera.py
   · Lista VIP só com a caixa marcada (regra A+B das promoções). */
(function () {
  if (window.__listaEspera) return; window.__listaEspera = 1;
  var css = document.createElement("style");
  css.textContent =
    "#le-fundo{position:fixed;inset:0;z-index:10000;background:rgba(8,4,20,.72);display:none;align-items:center;justify-content:center;padding:16px}" +
    "#le-fundo.aberto{display:flex}" +
    "#le-fundo .le-caixa{position:relative;width:min(27rem,100%);max-height:calc(100vh - 32px);overflow:auto;background:linear-gradient(160deg,#2a1d55,#170f33);color:#f3ecff;border:1px solid rgba(243,198,74,.55);border-radius:1.2rem;padding:1.3rem 1.2rem 1.1rem;box-shadow:0 20px 60px rgba(0,0,0,.6);font-family:Inter,system-ui,sans-serif}" +
    "#le-fundo h4{font-family:Cinzel,Georgia,serif;color:#ffd978;font-size:1.25rem;margin:0 1.6rem .4rem 0;line-height:1.25}" +
    "#le-fundo .le-txt{font-size:.93rem;line-height:1.5;opacity:.92;margin:0 0 .8rem}" +
    "#le-fundo label{display:block;font-size:.85rem;font-weight:600;margin:.55rem 0 0}" +
    "#le-fundo input:not([type=checkbox]),#le-fundo select{display:block;width:100%;box-sizing:border-box;margin-top:.25rem;padding:.6rem .7rem;border-radius:.6rem;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.07);color:#fff;font:inherit}" +
    "#le-fundo select option{color:#222}" +
    "#le-fundo .le-check{display:flex;gap:.5rem;align-items:flex-start;font-weight:400;line-height:1.4}" +
    "#le-fundo .le-check input{margin-top:.2rem}" +
    "#le-fundo .le-erro{color:#ff9d9d;font-size:.88rem;min-height:1.1em;margin:.5rem 0 0}" +
    "#le-fundo button[type=submit]{width:100%;margin-top:.7rem;padding:.8rem;border:0;border-radius:999px;font-weight:800;font-size:1rem;cursor:pointer;color:#2a0c18;background:linear-gradient(135deg,#ffe9a6,#e2a93a)}" +
    "#le-fundo .le-x{position:absolute;right:.7rem;top:.6rem;background:none;border:0;color:#fff;font-size:1.6rem;cursor:pointer;line-height:1}" +
    "#le-fundo .le-ok{font-size:1.02rem;line-height:1.5;text-align:center;margin:.6rem 0}";
  document.head.appendChild(css);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function abrir(item, planos) {
    var f = document.getElementById("le-fundo");
    if (!f) {
      f = document.createElement("div"); f.id = "le-fundo";
      f.addEventListener("click", function (ev) { if (ev.target === f || ev.target.closest(".le-x")) f.classList.remove("aberto"); });
      document.body.appendChild(f);
    }
    var pl = (planos || "").split("|").filter(Boolean);
    f.innerHTML = '<div class="le-caixa" role="dialog" aria-modal="true" aria-label="Lista de espera">' +
      '<button type="button" class="le-x" aria-label="Fechar">×</button>' +
      '<h4>⏳ ' + esc(item) + '</h4>' +
      '<p class="le-txt">Ainda não abriu. Deixe o seu contacto e avisamo-lo(a) por email (e por WhatsApp, se o deixar) assim que abrir, antes de abrir ao público.</p>' +
      '<form novalidate>' +
      (pl.length ? '<label>Que plano prefere?<select name="plano">' + pl.map(function (p) { return "<option>" + esc(p) + "</option>"; }).join("") + '<option>Ainda não sei</option></select></label>' : "") +
      '<label>Nome<input name="nome" autocomplete="name" required></label>' +
      '<label>Email<input name="email" type="email" autocomplete="email" required></label>' +
      '<label>WhatsApp <small>(opcional, com o indicativo, ex. +351 ou +55)</small><input name="tel" type="tel" autocomplete="tel" placeholder="+351 9xx xxx xxx"></label>' +
      '<label>País<select name="pais"><option>Portugal</option><option>Brasil</option><option>Outro país</option></select></label>' +
      '<label class="le-check"><input type="checkbox" name="novidades"> Quero também entrar na Lista VIP e receber promoções e novidades por email (pode sair quando quiser)</label>' +
      '<p class="le-erro" role="alert"></p>' +
      '<button type="submit">✨ Avisem-me quando abrir</button>' +
      '</form><div class="le-feito" hidden><p class="le-ok">✅ Obrigado! Está na lista de espera de <b>' + esc(item) + '</b>. Será dos primeiros a saber.</p></div></div>';
    f.classList.add("aberto");
    var fm = f.querySelector("form");
    fm.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = function (n) { return fm.elements[n] ? (fm.elements[n].value || "").trim() : ""; };
      var erro = function (m) { f.querySelector(".le-erro").textContent = m; };
      var nome = v("nome"), email = v("email"), tel = v("tel");
      if (nome.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) return erro("Escreva o seu nome, por favor.");
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email)) return erro("Escreva um email válido: é por lá que o avisamos.");
      if (tel && tel.replace(/\D/g, "").length < 9) return erro("O número de WhatsApp parece incompleto.");
      var b = fm.querySelector("button[type=submit]"); b.disabled = true; b.textContent = "A registar…";
      fetch("/notify", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: "lista-espera", data: { name: nome, email: email, phone: tel, country: v("pais"), item: item, plano: v("plano"),
          area: "⏳ Lista de espera: " + item, pagina: location.pathname, novidades: fm.elements.novidades.checked } }) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); fm.hidden = true; f.querySelector(".le-feito").hidden = false; })
        .catch(function () { b.disabled = false; b.textContent = "✨ Avisem-me quando abrir"; erro("Não consegui registar agora. Tente outra vez daqui a um minuto."); });
    });
    setTimeout(function () { var i = fm.querySelector("select[name=plano], input[name=nome]"); if (i) i.focus(); }, 50);
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-espera]");
    if (b) { ev.preventDefault(); abrir(b.getAttribute("data-espera"), b.getAttribute("data-planos")); }
  });
  window.listaEspera = abrir;
})();
