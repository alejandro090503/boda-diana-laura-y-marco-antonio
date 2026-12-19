// INSERTAR: dentro del <script> principal del index, al final (no depende de GSAP; solo activa las animaciones CSS cuando la sección es visible)
(function(){
  var s = document.getElementById('dresscode'); if (!s) return;
  if (!('IntersectionObserver' in window)) { s.classList.add('dc-on'); return; }
  new IntersectionObserver(function(es){ es.forEach(function(e){ s.classList.toggle('dc-on', e.isIntersecting); }); }, { threshold: .08 }).observe(s);
})();
