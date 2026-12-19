// INSERTAR: reemplaza el bloque "RSVP · PANEL INTEGRATION" (IIFE con PANEL_API) del <script> del index. Mismo endpoint/contrato del panel; mensaje = "Alergias: …"
(function(){
  var API = 'https://panel-invitados.vercel.app/api/confirmar';
  var URL_BODA = 'https://boda-diana-laura-y-marco-antonio.vercel.app';
  var DEADLINE = new Date('2027-06-30T23:59:59-06:00');
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var qs = new URLSearchParams(location.search);
  var para = (qs.get('para') || '').trim();
  var pases = Math.max(1, Math.min(20, parseInt(qs.get('pases'), 10) || 1));
  var frozen = new Date() > DEADLINE;
  var estado = null, savedNames = [], enviando = false;
  function $(id){ return document.getElementById(id); }
  var hi = $('rsvp-hi'), note = $('rsvp-pases-note'), disp = $('rsvp-pases-display'), num = $('rsvp-pases-num');
  var fields = $('rsvp-fields'), btn = $('rsvp-confirm-btn'), btnText = $('rsvp-btn-text');
  var yes = $('btnYes'), no = $('btnNo'), fb = $('rsvp-feedback');
  var bandejaEl = $('rsvp-bandeja'), graciasEl = $('rsvp-gracias');
  var gTitleEl = $('rsvp-gracias-title'), gSubEl = $('rsvp-gracias-sub'), editarBtn = $('rsvp-editar-btn');
  var aleWrap = $('rv-ale-wrap'), aleBtn = $('rv-ale-btn'), aleBox = $('rv-ale'), aleEl = $('rv-ale-txt');
  if (!btn || !yes || !no) return;

  function paseText(){ note.textContent = pases === 1 ? 'Hemos reservado un lugar para ti.' : 'Hemos reservado ' + pases + ' lugares en tu honor.'; }
  function setFeedback(t, c){ fb.textContent = t; fb.className = 'rv-feedback' + (c ? ' ' + c : ''); }
  if (para){ hi.textContent = para; hi.style.display = ''; }
  num.textContent = pases; disp.style.display = ''; paseText();

  function buildFields(){
    fields.innerHTML = '';
    for (var i = 0; i < pases; i++){
      var inp = document.createElement('input'); inp.type = 'text'; inp.className = 'rv-input';
      inp.placeholder = 'Nombre completo del invitado ' + (i + 1); inp.autocomplete = 'name';
      if (savedNames[i]) inp.value = savedNames[i];
      fields.appendChild(inp);
    }
  }
  function abrirAlergias(abrir){
    aleBox.style.display = abrir ? '' : 'none';
    aleBtn.setAttribute('aria-expanded', abrir ? 'true' : 'false');
  }
  aleBtn.addEventListener('click', function(){
    if (frozen) return;
    var abrir = aleBtn.getAttribute('aria-expanded') !== 'true';
    abrirAlergias(abrir); if (abrir) aleEl.focus();
  });
  function armarMensaje(){
    var a = aleEl.value.replace(/\s*\n+\s*/g, ' ').trim();
    return (estado === 'confirmado' && a) ? 'Alergias: ' + a : '';
  }
  function repartirMensaje(m){
    var r = /^Alergias:[ \t]*([\s\S]*?)(?:\n\n[\s\S]*)?$/.exec(m || '');
    aleEl.value = r ? (r[1] || '').trim() : '';
    if (aleEl.value) abrirAlergias(true);
  }
  function selectRsvp(v){
    estado = v; yes.classList.toggle('on', v === 'confirmado'); no.classList.toggle('on', v === 'declino');
    if (v === 'confirmado'){ buildFields(); fields.style.display = ''; aleWrap.style.display = ''; }
    else { fields.innerHTML = ''; fields.style.display = 'none'; aleWrap.style.display = 'none'; abrirAlergias(false); }
  }
  yes.addEventListener('click', function(){ if (!frozen) selectRsvp('confirmado'); });
  no.addEventListener('click', function(){ if (!frozen) selectRsvp('declino'); });

  function mostrarGracias(est, nombres){
    if (est === 'confirmado'){
      gTitleEl.textContent = '¡Gracias por confirmar!';
      gSubEl.textContent = nombres.length === 1 ? 'Te esperamos, ' + nombres[0] + '.' : 'Confirmamos ' + nombres.length + ' lugares: ' + nombres.join(', ') + '.';
    } else {
      gTitleEl.textContent = 'Gracias por avisarnos';
      gSubEl.textContent = 'Lamentamos que no puedas acompañarnos. Te vamos a extrañar.';
    }
    bandejaEl.style.display = 'none'; graciasEl.style.display = '';
  }
  editarBtn.addEventListener('click', function(){ if (!frozen){ graciasEl.style.display = 'none'; bandejaEl.style.display = ''; setFeedback('', ''); } });

  function confetti(){
    if (RM) return;
    var cols = ['#688237', '#3f5222', '#c1bc7a', '#D4AF37', '#f3dcbc'];
    for (var i = 0; i < 70; i++){
      var c = document.createElement('i'); c.className = 'rv-confetti';
      c.style.left = Math.random() * 100 + 'vw'; c.style.background = cols[i % cols.length];
      document.body.appendChild(c);
      c.animate([{ transform: 'translateY(0) rotate(0)', opacity: 1 }, { transform: 'translateY(' + (innerHeight + 40) + 'px) translateX(' + (Math.random() * 120 - 60) + 'px) rotate(' + (Math.random() * 720) + 'deg)', opacity: .8 }],
        { duration: 2200 + Math.random() * 1600, delay: Math.random() * 400, easing: 'cubic-bezier(.2,.6,.4,1)' }).onfinish = (function(el){ return function(){ el.remove(); }; })(c);
    }
  }

  if (frozen){
    yes.disabled = no.disabled = btn.disabled = editarBtn.disabled = aleBtn.disabled = aleEl.disabled = true;
    btnText.textContent = 'Confirmaciones cerradas';
    setFeedback('La fecha límite para confirmar ya pasó.', 'err');
  }

  if (para){
    // Guard: se bloquea hasta conocer los pases reales del panel
    if (!frozen) yes.disabled = no.disabled = true;
    fetch(API + '?nombre=' + encodeURIComponent(para) + '&url_boda=' + encodeURIComponent(URL_BODA))
      .then(function(r){ return r.json(); })
      .then(function(d){
        var inv = d && d.invitado;
        if (inv && inv.pases){ pases = Math.max(1, Math.min(20, parseInt(inv.pases, 10) || pases)); num.textContent = pases; paseText(); }
        if (!frozen) yes.disabled = no.disabled = false;
        if (inv && (inv.estado === 'confirmado' || inv.estado === 'declino')){
          savedNames = inv.nombres_confirmados || [];
          selectRsvp(inv.estado);
          if (inv.mensaje) repartirMensaje(inv.mensaje);
          btnText.textContent = 'Actualizar respuesta';
          mostrarGracias(inv.estado, savedNames);
        }
      }).catch(function(){ if (!frozen) yes.disabled = no.disabled = false; });
  }

  btn.addEventListener('click', function(){
    if (frozen || enviando) return;
    if (!estado){ setFeedback('Elige si asistirás o no.', 'err'); return; }
    var nombres = [];
    if (estado === 'confirmado'){
      fields.querySelectorAll('input').forEach(function(i){ var v = i.value.trim(); if (v) nombres.push(v); });
      if (!nombres.length){ setFeedback('Escribe al menos un nombre.', 'err'); return; }
    }
    enviando = true; btn.disabled = true; setFeedback('Enviando…', '');
    fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ nombre: para || 'Invitado', url_boda: URL_BODA, estado: estado,
        pases_confirmados: estado === 'confirmado' ? nombres.length : 0, nombres_confirmados: nombres, mensaje: armarMensaje() }) })
      .then(function(r){ return r.json().then(function(d){ return { ok: r.ok, d: d }; }); })
      .then(function(res){
        enviando = false; btn.disabled = false;
        if (!res.ok || (res.d && res.d.ok === false)){ setFeedback('No pudimos registrar tu respuesta. Intenta de nuevo.', 'err'); return; }
        savedNames = nombres; btnText.textContent = 'Actualizar respuesta'; setFeedback('', '');
        mostrarGracias(estado, nombres);
        if (estado === 'confirmado') confetti();
      })
      .catch(function(){ enviando = false; btn.disabled = false; setFeedback('Sin conexión. Intenta de nuevo.', 'err'); });
  });
})();
