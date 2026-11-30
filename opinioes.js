/* opinioes.js — 30/11/2026, análise imacursos (ponto 2), pedido dele «faz todos os pontos».
   Opiniões REAIS de clientes, com schema Review — nunca inventadas, nunca sem consentimento, nunca com nome completo.
   · Mostra as opiniões APROVADAS (/avaliacoes.json, escrito só pelo ~/opinioes.py quando ele aprova).
   · O formulário «Deixar a minha opinião» manda ao /notify como «opiniao»; fica POR APROVAR no cofre.
     Sem a caixa do consentimento marcada, nem se envia.
   · Uso: <div class="gt-opinioes" data-servico="Curso de Tarot" data-schema="https://genialtarot.com/curso-de-tarot#curso"></div>
     data-servico vazio = todas · data-schema (opcional) = o @id do Course/Product da página, para o Google ligar as
     opiniões a ESSE produto (só se põe o schema quando há pelo menos uma opinião aprovada desse serviço). */
(function () {
  if (window.__opinioes) return; window.__opinioes = 1;
  var SERVICOS = ["Consulta de Tarot", "Curso de Tarot", "Mapa Astral", "Mapa do Amor", "O Seu 2027", "Leia o Tarot Sem Decorar",
                  "Rezas e benzeduras", "Consultório Virtual", "Outro"];
  var css = document.createElement("style");
  css.textContent =
    ".gt-op{font-family:Inter,system-ui,sans-serif;margin:1.6rem 0}" +
    ".gt-op h2{font-family:Cinzel,Georgia,serif;color:#ffd978;text-align:center;font-size:clamp(1.3rem,4vw,1.7rem);margin:0 0 .4rem}" +
    ".gt-op .op-media{text-align:center;margin:0 0 1rem;opacity:.9}" +
    ".gt-op .op-grelha{display:grid;gap:.8rem;grid-template-columns:repeat(auto-fill,minmax(16rem,1fr))}" +
    ".gt-op .op-c{background:rgba(30,20,64,.75);border:1px solid rgba(243,198,74,.35);border-radius:1rem;padding:1rem}" +
    ".gt-op .op-est{color:#f3c64a;letter-spacing:2px}" +
    ".gt-op .op-t{margin:.45rem 0 .55rem;line-height:1.55;font-style:italic}" +
    ".gt-op .op-q{font-size:.85rem;opacity:.8}" +
    ".gt-op .op-vazio{text-align:center;opacity:.85;line-height:1.5}" +
    ".gt-op .op-btn{display:block;margin:1rem auto 0;padding:.75rem 1.4rem;border:0;border-radius:999px;font-weight:800;cursor:pointer;color:#2a0c18;background:linear-gradient(135deg,#ffe9a6,#e2a93a);font-size:.98rem}" +
    ".gt-op form{max-width:30rem;margin:1rem auto 0;background:rgba(30,20,64,.75);border:1px solid rgba(243,198,74,.35);border-radius:1rem;padding:1rem 1.1rem}" +
    ".gt-op label{display:block;font-size:.86rem;font-weight:600;margin:.55rem 0 0}" +
    ".gt-op input:not([type=checkbox]):not([type=radio]),.gt-op select,.gt-op textarea{display:block;width:100%;box-sizing:border-box;margin-top:.25rem;padding:.6rem .7rem;border-radius:.6rem;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.07);color:inherit;font:inherit}" +
    ".gt-op select option{color:#222}.gt-op textarea{min-height:7rem;resize:vertical}" +
    ".gt-op .op-notas{display:flex;gap:.3rem;margin-top:.3rem}.gt-op .op-notas label{margin:0;font-size:1.6rem;cursor:pointer;color:#6d5a99}" +
    ".gt-op .op-notas input{position:absolute;opacity:0;width:1px;height:1px}.gt-op .op-notas label.on{color:#f3c64a}" +
    ".gt-op .op-check{display:flex;gap:.5rem;align-items:flex-start;font-weight:400;line-height:1.45}.gt-op .op-check input{margin-top:.25rem}" +
    ".gt-op .op-priv{font-size:.8rem;opacity:.75;margin:.25rem 0 0;font-weight:400}" +
    ".gt-op .op-erro{color:#ff9d9d;font-size:.88rem;min-height:1.1em;margin:.5rem 0 0}" +
    ".gt-op .op-ok{text-align:center;line-height:1.5;margin:1rem 0 0}";
  document.head.appendChild(css);
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function estrelas(n) { n = Math.max(1, Math.min(5, n | 0)); return "★★★★★".slice(0, n) + "☆☆☆☆☆".slice(0, 5 - n); }
  // «Maria da Silva Santos» → «Maria S.» (nunca o nome completo)
  function publico(nome) {
    var p = String(nome || "").trim().split(/\s+/).filter(function (x) { return !/^(da|de|do|das|dos|e)$/i.test(x); });
    if (!p.length) return ""; return p[0] + (p.length > 1 ? " " + p[p.length - 1].charAt(0).toUpperCase() + "." : "");
  }

  function montar(el, todas) {
    var serv = el.getAttribute("data-servico") || "";
    var L = (todas || []).filter(function (o) { return !serv || o.servico === serv; });
    // sem opiniões aprovadas: só um convite discreto (sem título nem «ainda não há»)
    var h = '<section class="gt-op">' + (L.length ? '<h2>💬 O que dizem os clientes</h2>' : '');
    if (L.length) {
      var med = L.reduce(function (a, o) { return a + (+o.nota || 0); }, 0) / L.length;
      h += '<p class="op-media"><span class="op-est">' + estrelas(Math.round(med)) + '</span> ' + med.toFixed(1).replace(".", ",") + ' de 5 · ' + L.length + (L.length === 1 ? " opinião" : " opiniões") + ' verificadas</p>';
      h += '<div class="op-grelha">' + L.map(function (o) {
        return '<figure class="op-c"><span class="op-est" aria-label="' + o.nota + ' em 5">' + estrelas(o.nota) + '</span>' +
          '<blockquote class="op-t">«' + esc(o.texto) + '»</blockquote><figcaption class="op-q">— ' + esc(o.publico) + (o.pais ? ", " + esc(o.pais) : "") +
          (o.servico ? " · " + esc(o.servico) : "") + (o.data ? " · " + esc(o.data.slice(8, 10) + "/" + o.data.slice(5, 7) + "/" + o.data.slice(0, 4)) : "") + '</figcaption></figure>';
      }).join("") + '</div>';
    } else {
      h += '<p class="op-vazio">Já foi ' + (/^Curso/.test(serv) ? "aluno(a)" : "cliente") + '? A sua opinião ajuda quem está a decidir. Só publicamos com a sua autorização, com o primeiro nome e a inicial do apelido.</p>';
    }
    h += '<button type="button" class="op-btn">✍️ Deixar a minha opinião</button><div class="op-form"></div></section>';
    el.innerHTML = h;
    el.querySelector(".op-btn").addEventListener("click", function () { this.hidden = true; formulario(el.querySelector(".op-form"), serv); });

    // schema: só com opiniões aprovadas deste serviço, ligado ao produto/curso da página
    var id = el.getAttribute("data-schema");
    if (id && L.length) {
      var med2 = L.reduce(function (a, o) { return a + (+o.nota || 0); }, 0) / L.length;
      var j = { "@context": "https://schema.org", "@id": id,
        "aggregateRating": { "@type": "AggregateRating", "ratingValue": med2.toFixed(1), "reviewCount": L.length, "bestRating": 5, "worstRating": 1 },
        "review": L.slice(0, 20).map(function (o) { return { "@type": "Review", "reviewRating": { "@type": "Rating", "ratingValue": o.nota, "bestRating": 5 },
          "author": { "@type": "Person", "name": o.publico }, "datePublished": o.data, "reviewBody": o.texto }; }) };
      var s = document.createElement("script"); s.type = "application/ld+json"; s.textContent = JSON.stringify(j); document.head.appendChild(s);
    }
  }

  function formulario(box, serv) {
    box.innerHTML = '<form novalidate>' +
      '<label>Sobre o quê?<select name="servico">' + SERVICOS.map(function (s) { return "<option" + (s === serv ? " selected" : "") + ">" + esc(s) + "</option>"; }).join("") + '</select></label>' +
      '<div role="radiogroup" aria-label="A sua nota" style="margin-top:.55rem;font-size:.86rem;font-weight:600">A sua nota<span class="op-notas">' + [1, 2, 3, 4, 5].map(function (n) { return '<label class="on"><input type="radio" name="nota" value="' + n + '"' + (n === 5 ? " checked" : "") + '>★</label>'; }).join("") + '</span></div>' +
      '<label>A sua opinião<textarea name="texto" maxlength="900" placeholder="Conte como foi, por palavras suas."></textarea></label>' +
      '<label>Nome<input name="nome" autocomplete="name"><p class="op-priv">Publica-se só o primeiro nome e a inicial do apelido: <b class="op-pub">—</b></p></label>' +
      '<label>Email<input name="email" type="email" autocomplete="email"><p class="op-priv">Não é publicado. Serve só para confirmarmos que foi cliente.</p></label>' +
      '<label>País<select name="pais"><option>Portugal</option><option>Brasil</option><option>Outro país</option></select></label>' +
      '<label class="op-check"><input type="checkbox" name="consentimento"> Autorizo o Genial Tarot a publicar esta opinião no site, com o meu primeiro nome, a inicial do apelido e o país.</label>' +
      '<p class="op-erro" role="alert"></p><button type="submit" class="op-btn">Enviar a minha opinião</button></form>' +
      '<p class="op-ok" hidden>✅ Obrigado! A sua opinião foi recebida e aparece no site depois de confirmada pelo Mestre Alberto.</p>';
    var fm = box.querySelector("form");
    var estr = box.querySelectorAll(".op-notas label");
    fm.addEventListener("change", function () {
      var n = +(fm.querySelector("input[name=nota]:checked") || {}).value || 5;
      Array.prototype.forEach.call(estr, function (l, i) { l.classList.toggle("on", i < n); });
    });
    fm.elements.nome.addEventListener("input", function () { box.querySelector(".op-pub").textContent = publico(this.value) || "—"; });
    fm.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = function (n) { return (fm.elements[n].value || "").trim(); }, erro = function (m) { box.querySelector(".op-erro").textContent = m; };
      var texto = v("texto"), nome = v("nome"), email = v("email");
      if (texto.length < 15) return erro("Escreva um pouco mais sobre como foi, por favor.");
      if (nome.replace(/[^A-Za-zÀ-ÿ]/g, "").length < 2) return erro("Escreva o seu nome, por favor.");
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email)) return erro("Escreva um email válido.");
      if (!fm.elements.consentimento.checked) return erro("Para publicarmos, precisamos da sua autorização (a caixa acima).");
      var b = fm.querySelector("button[type=submit]"); b.disabled = true; b.textContent = "A enviar…";
      fetch("/notify", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: "opiniao", data: { name: nome, email: email, country: v("pais"), servico: v("servico"),
          nota: +(fm.querySelector("input[name=nota]:checked") || {}).value || 5, texto: texto, publico: publico(nome),
          consentimento: true, area: "💬 Opinião: " + v("servico"), pagina: location.pathname } }) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); fm.hidden = true; box.querySelector(".op-ok").hidden = false; })
        .catch(function () { b.disabled = false; b.textContent = "Enviar a minha opinião"; erro("Não consegui enviar agora. Tente outra vez daqui a um minuto."); });
    });
  }

  function arrancar() {
    var els = document.querySelectorAll(".gt-opinioes"); if (!els.length) return;
    fetch("/avaliacoes.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; })
      .then(function (L) { Array.prototype.forEach.call(els, function (el) { montar(el, Array.isArray(L) ? L : []); }); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arrancar); else arrancar();
})();
