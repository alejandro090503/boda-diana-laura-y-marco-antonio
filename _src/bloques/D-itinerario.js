/* INSERTAR: al final del script principal (tras GSAP/ScrollTrigger); llamar initItinerario() una vez. El scroll conduce una estela de luz por la línea; cada punto se enciende con chispa, y tocar una fila hace pulso + chispa. */
function initItinerario(){
  var zz=document.getElementById('sItiWrap'),line=document.getElementById('sItiLine');if(!zz||!line||zz.dataset.luz)return;zz.dataset.luz='1';
  var rows=[].slice.call(zz.querySelectorAll('.sit-row')),svg=document.getElementById('sItiSvg'),NS='http://www.w3.org/2000/svg';
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  rows.forEach(function(r){function tap(){r.classList.remove('is-tap');void r.offsetWidth;r.classList.add('is-tap');clearTimeout(r._t);r._t=setTimeout(function(){r.classList.remove('is-tap')},1000)}
    r.addEventListener('click',tap);r.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tap()}})});
  if(reduce){rows.forEach(function(r){r.classList.add('is-lit')});line.setAttribute('points','0,0 0,1');return}
  function poly(c,antes){var p=document.createElementNS(NS,'polyline');p.setAttribute('class',c);p.setAttribute('pathLength','1');if(antes)svg.insertBefore(p,line);else svg.appendChild(p);return p}
  var track=poly('sit-track',true),colas=[{el:poly('sit-t1'),px:118},{el:poly('sit-t2'),px:74},{el:poly('sit-t3'),px:34}];
  var head=document.createElement('i'),core=document.createElement('b');head.className='sit-head';head.setAttribute('aria-hidden','true');head.appendChild(core);zz.appendChild(head);
  var H=1,cx=0,hitos=[],meta=0,p=-1,raf=0,last=0;
  function geo(){var r=zz.getBoundingClientRect();H=zz.offsetHeight;cx=zz.offsetWidth/2;var s=cx+',0 '+cx+','+H;
    [line,track].concat(colas.map(function(c){return c.el})).forEach(function(e){e.setAttribute('points',s)});
    hitos=rows.map(function(r){var d=r.querySelector('.sit-dot');return(r.offsetTop+d.offsetTop+d.offsetHeight/2)/H})}
  function pinta(vel){var d=p*H;line.style.strokeDashoffset=1-p;
    colas.forEach(function(c){var largo=Math.min(d,c.px)/H;c.el.style.strokeDasharray=largo+' 2';c.el.style.strokeDashoffset=-(p-largo);c.el.style.opacity=p>.002?1:0});
    var esc=.8+Math.min(.42,Math.abs(vel)*7);head.style.transform='translate3d('+cx+'px,'+d.toFixed(1)+'px,0) rotate(90deg) scale('+esc.toFixed(3)+')';
    head.classList.toggle('is-on',p>.003);rows.forEach(function(r,i){r.classList.toggle('is-lit',p>=(hitos[i]||0)-.004&&p>.001)})}
  function loop(now){raf=0;var dt=last?Math.min((now-last)/1000,.05):.016;last=now;var dv=meta-p;p+=dv*(1-Math.exp(-dt/.17));var q=Math.abs(meta-p)<.0005;if(q)p=meta;pinta(q?0:dv);if(!q)raf=requestAnimationFrame(loop);else last=0}
  function kick(){if(!raf)raf=requestAnimationFrame(loop)}
  ScrollTrigger.create({trigger:zz,start:'top 78%',end:'bottom 58%',onUpdate:function(s){meta=s.progress;kick()},onRefresh:function(s){geo();meta=s.progress;if(p<0)p=meta;kick()}});
  geo();addEventListener('resize',function(){geo();kick()});addEventListener('load',function(){geo();kick()});
}
