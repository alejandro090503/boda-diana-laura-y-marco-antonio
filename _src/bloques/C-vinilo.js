// INSERTAR: NADA que reemplazar. El JS existente (index ~l.1935-1995, startMusic + click en vinylBtn + play/pause -> is-playing) usa getElementById('music-btn') y classList 'is-playing'/'is-ready': funciona sin cambios con .vn-btn.
// Opcional: actualizar aria-label al estado (pegar dentro del <script> principal):
(function(){
  var b=document.getElementById('music-btn'),a=document.getElementById('music');
  if(!b||!a)return;
  function s(){b.setAttribute('aria-label',a.paused?'Reproducir música':'Pausar música')}
  ['play','pause','ended'].forEach(function(ev){a.addEventListener(ev,s)});s();
})();
