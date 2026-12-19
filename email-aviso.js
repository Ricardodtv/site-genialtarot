// 19/12/2026 (ele: «tenta avisar a pessoa se voltar ao site que deve retificar o email»). Quando o email de alguém não existe
// (o correio devolveu), avisa: 1) ao escrevê-lo num formulário; 2) numa faixa, quando volta ao site no mesmo aparelho.
// O email nunca sai daqui para a pergunta: só vai a impressão digital (SHA-256). No aparelho também só fica essa.
(function () {
  if (!window.crypto || !crypto.subtle || !window.fetch) return;
  var CH = "gt_eh", RE = /^[^@\s<>"']+@[^@\s<>"']+\.[A-Za-z]{2,}$/, sabe = {};
  var guarda = function (h) { try { localStorage.setItem(CH, h); } catch (e) {} };
  var hash = function (em) {
    return crypto.subtle.digest("SHA-256", new TextEncoder().encode(em.trim().toLowerCase())).then(function (b) {
      return Array.prototype.map.call(new Uint8Array(b), function (x) { return x.toString(16).padStart(2, "0"); }).join("").slice(0, 40); });
  };
  var mau = function (h) {
    if (!(h in sabe)) sabe[h] = fetch("/api/email-estado?h=" + h).then(function (r) { return r.json(); }).then(function (j) { return j.existe === false; }).catch(function () { return false; });
    return sabe[h];
  };
  document.addEventListener("change", function (ev) {
    var i = ev.target;
    if (!i || i.tagName !== "INPUT" || i.type !== "email" || i.closest("#gt-email-faixa")) return;
    var a = i.parentNode.querySelector(".gt-email-mau"); if (a) a.remove();
    var v = i.value.trim(); if (!RE.test(v)) return;
    hash(v).then(function (h) { guarda(h); return mau(h); }).then(function (m) {
      if (!m || i.value.trim() !== v) return;
      var p = document.createElement("p"); p.className = "gt-email-mau"; p.setAttribute("role", "alert");
      p.style.cssText = "margin:6px 0 0;padding:8px 12px;border-radius:10px;background:#fff1d6;color:#5a2d00;font-size:15px;line-height:1.4;text-align:left";
      p.textContent = "Este email não existe: as mensagens que lhe enviámos voltaram para trás. Confirme se está bem escrito, por favor.";
      i.insertAdjacentElement("afterend", p);
    });
  }, true);
  var h0 = ""; try { if (!sessionStorage.getItem("gt_ef")) h0 = localStorage.getItem(CH) || ""; } catch (e) {}
  if (!/^[0-9a-f]{40}$/.test(h0)) return;
  mau(h0).then(function (m) {
    if (!m) return;
    var f = document.createElement("form"); f.id = "gt-email-faixa"; f.noValidate = true; f.setAttribute("aria-label", "Corrigir o email");
    f.style.cssText = "position:relative;z-index:50;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;padding:12px 44px 12px 16px;background:#fff1d6;color:#5a2d00;font:16px/1.4 system-ui,sans-serif;text-align:center";
    f.innerHTML = '<span style="flex:1 1 320px;max-width:560px">✉️ <b>O email que nos deixou não existe.</b> As nossas mensagens voltaram para trás. Escreva aqui o email certo:</span>'
      + '<input type="email" autocomplete="email" aria-label="O seu email certo" placeholder="o seu email" style="flex:1 1 200px;max-width:300px;min-height:44px;padding:8px 12px;border:1px solid #b98530;border-radius:10px;background:#fff;color:#222;font-size:16px;box-sizing:border-box">'
      + '<button style="min-height:44px;padding:8px 18px;border:0;border-radius:10px;background:#5a2d82;color:#fff;font-size:16px;font-weight:700;cursor:pointer">Corrigir</button>'
      + '<button type="button" aria-label="Fechar" style="position:absolute;right:4px;top:4px;width:40px;height:40px;border:0;background:none;color:#5a2d00;font-size:20px;cursor:pointer">✕</button><span role="status" style="flex-basis:100%"></span>';
    var i = f.querySelector("input"), bt = f.querySelectorAll("button"), s = f.lastChild;
    bt[1].onclick = function () { try { sessionStorage.setItem("gt_ef", "1"); } catch (e) {} f.remove(); };
    f.onsubmit = function (ev) {
      ev.preventDefault(); ev.stopPropagation(); var v = i.value.trim();
      if (!RE.test(v)) { s.textContent = "Confirme o email, por favor."; return; }
      bt[0].disabled = true;
      hash(v).then(function (h) {
        return mau(h).then(function (m2) {
          if (m2) { s.textContent = "Esse é o email que não existe. Confirme letra a letra, por favor."; bt[0].disabled = false; return; }
          return fetch("/api/email-corrigir", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ h: h0, novo: v }) })
            .then(function (r) { if (!r.ok) throw 0; guarda(h); f.textContent = "✅ Obrigado! Recebemos o seu email certo."; });
        });
      }).catch(function () { s.textContent = "Não consegui enviar agora. Tente outra vez, por favor."; bt[0].disabled = false; });
    };
    document.body.insertBefore(f, document.body.firstChild);
  });
})();
