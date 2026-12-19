/* INSERTAR: (1) en el script principal, REEMPLAZA las líneas `const pChars = splitToChars(document.querySelector('.hero-name-p'));` y `const lChars = ...('.hero-name-l');` por las dos de abajo (los nombres ya vienen en el HTML con lp-cascada; se anima el bloque entero, no letra por letra). (2) el resto (polvo de estrellas) va al final del script principal. */
const pChars = [document.querySelector('.hero-name-p')];
const lChars = [document.querySelector('.hero-name-l')];

/* Polvo de estrellas doradas en la portada (canvas, solo visible, pausa con pestaña oculta) */
(function(){
  var cv=document.querySelector('.hero-polvo');if(!cv)return;
  var cx=cv.getContext('2d'),W=0,H=0,dpr=Math.min(devicePixelRatio||1,2),P=[],raf=0,vis=true;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0)}
  function mk(){return{x:Math.random()*W,y:Math.random()*H,r:.6+Math.random()*1.9,vy:-(.1+Math.random()*.3),vx:(Math.random()-.5)*.18,ph:Math.random()*6.28,sp:.6+Math.random()*1.6,star:Math.random()<.3}}
  function star(x,y,r,a){cx.globalAlpha=a;cx.beginPath();for(var i=0;i<8;i++){var g=i*Math.PI/4,q=i%2?r*.28:r*2.4;cx.lineTo(x+Math.cos(g)*q,y+Math.sin(g)*q)}cx.closePath();cx.fill()}
  function draw(t){raf=0;cx.clearRect(0,0,W,H);
    P.forEach(function(p){p.x+=p.vx;p.y+=p.vy;if(p.y<-8){p.y=H+8;p.x=Math.random()*W}
      var a=.35+.65*Math.abs(Math.sin(t/1000*p.sp+p.ph));cx.fillStyle=p.star?'#f2dc8c':'#e6c76a';
      if(p.star)star(p.x,p.y,p.r*1.3,a);else{cx.globalAlpha=a*.85;cx.beginPath();cx.arc(p.x,p.y,p.r,0,6.283);cx.fill()}});
    cx.globalAlpha=1;if(vis&&!document.hidden&&!reduce)raf=requestAnimationFrame(draw)}
  function go(){if(!raf&&vis&&!document.hidden)raf=requestAnimationFrame(draw)}
  size();for(var i=0;i<(innerWidth<600?38:70);i++)P.push(mk());
  if(reduce){draw(1500);return}
  new IntersectionObserver(function(e){vis=e[0].isIntersecting;go()}).observe(cv);
  document.addEventListener('visibilitychange',go);addEventListener('resize',function(){size()});go();
})();
