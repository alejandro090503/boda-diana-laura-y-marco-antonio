/* INSERTAR: dentro del <script> principal, al final del DOMContentLoaded/init (tras ensamblar las secciones); es una función autónoma initBrillo() y se llama una vez */
function initBrillo(){
  var n=0;
  function flare(p,x,y,s){var f=document.createElement('i'),b=document.createElement('b');f.className='kx-flare';f.setAttribute('aria-hidden','true');
    f.style.setProperty('--x',x);f.style.setProperty('--y',y);f.style.setProperty('--s',s||1);
    var dur=8+(n%3);f.style.setProperty('--dur',dur+'s');f.style.setProperty('--del',(-((n*.618034)%1)*dur).toFixed(2)+'s');f.appendChild(b);p.appendChild(f);n++}
  function capa(p,cl,hijo,k){var e=document.createElement('i');e.className=cl;e.setAttribute('aria-hidden','true');
    if(hijo){var h=document.createElement('i');h.style.setProperty('--del',(-(k*2.7)).toFixed(1)+'s');e.appendChild(h)}p.appendChild(e)}
  document.querySelectorAll('.loc-card,.familia-card,.padrino-card,.clabe-card').forEach(function(c,k){
    if(c.querySelector(':scope > .kx-rim'))return;
    if(getComputedStyle(c).position==='static')c.style.position='relative';
    capa(c,'kx-halo');capa(c,'kx-sheen',1,k);capa(c,'kx-line');capa(c,'kx-rim',1,k);
    flare(c,'7%','0',.92);flare(c,'90%','100%',.7);
  });
  document.querySelectorAll('.cd-num').forEach(function(e,i){var b=e.parentNode;if(b.querySelector('.kx-flare'))return;if(getComputedStyle(b).position==='static')b.style.position='relative';
    if(i===0)flare(b,'18%','8%',.4)});
}
