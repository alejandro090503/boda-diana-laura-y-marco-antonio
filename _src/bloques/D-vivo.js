/* INSERTAR: al final del script principal (función autónoma; llamar initVivo() una vez al terminar de ensamblar). Un solo motor: dibuja una flor de durazno con ramita de olivo en un canvas fuera de pantalla y cada .kv-c visible copia el cuadro. Luz calculada por zona (pétalo/hoja) con la luz girando; acabado dorado. */
function initVivo(){
  var cs=[].slice.call(document.querySelectorAll('.kv-c'));if(!cs.length)return;
  var S=240,off=document.createElement('canvas');off.width=off.height=S;var g=off.getContext('2d');
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=new Set(),raf=0;
  var M=['#8a6d1a','#c9a234','#f2dc8c'];
  function mix(a,b,t){return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
  function rgb(c){return'rgb('+(c[0]|0)+','+(c[1]|0)+','+(c[2]|0)+')'}
  var peachD=[222,150,112],peachM=[243,190,150],peachL=[255,236,214],goldD=[138,109,26],goldM=[201,162,52],goldL=[242,220,140],olD=[63,82,34],olM=[104,130,55],olL=[193,188,122];
  function ramp(t,d,m,l){return t<.5?mix(d,m,t*2):mix(m,l,(t-.5)*2)}
  function petal(ang,L,t){ // pétalo con muesca; luz según ángulo respecto a la luz
    var i=Math.max(0,Math.cos(ang-L)*.5+.5),spec=Math.pow(i,6);
    g.save();g.rotate(ang);
    var gr=g.createLinearGradient(0,-8,0,-84);
    var base=ramp(.25+.55*i,peachD,peachM,peachL),tip=mix(base,goldM,.35+.3*i);
    gr.addColorStop(0,rgb(mix(base,goldD,.35)));gr.addColorStop(.55,rgb(base));gr.addColorStop(1,rgb(mix(tip,goldL,spec*.7)));
    g.beginPath();g.moveTo(0,-8);g.bezierCurveTo(-34,-22,-40,-68,-9,-86);g.quadraticCurveTo(0,-78,9,-86);g.bezierCurveTo(40,-68,34,-22,0,-8);g.closePath();
    g.fillStyle=gr;g.fill();
    var rim=g.createLinearGradient(-30,-20,30,-86);rim.addColorStop(0,rgb(ramp(.2+.7*i,goldD,goldM,goldL)));rim.addColorStop(1,rgb(ramp(.5+.5*i,goldD,goldM,goldL)));
    g.lineWidth=1.8;g.strokeStyle=rim;g.stroke();
    g.beginPath();g.moveTo(0,-14);g.quadraticCurveTo(2,-48,0,-74);g.lineWidth=.9;g.strokeStyle='rgba(138,109,26,'+(.25+.25*i)+')';g.stroke();
    if(spec>.2){var h=g.createRadialGradient(-8,-62,0,-8,-62,22);h.addColorStop(0,'rgba(255,248,214,'+(.75*spec)+')');h.addColorStop(1,'rgba(255,248,214,0)');g.fillStyle=h;g.fillRect(-40,-90,80,80)}
    g.restore();
  }
  function leaf(x,y,rot,L){
    var i=Math.max(0,Math.cos(rot-L)*.5+.5);g.save();g.translate(x,y);g.rotate(rot);
    var gr=g.createLinearGradient(-8,0,8,0);gr.addColorStop(0,rgb(ramp(.1+.5*i,olD,olM,olL)));gr.addColorStop(.5,rgb(ramp(.3+.6*i,olD,olM,olL)));gr.addColorStop(1,rgb(ramp(.05+.4*i,olD,olM,olL)));
    g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(14,-26,0,-58);g.quadraticCurveTo(-14,-26,0,0);g.fillStyle=gr;g.fill();
    g.lineWidth=1.1;g.strokeStyle=rgb(ramp(.3+.6*i,goldD,goldM,goldL));g.stroke();
    g.beginPath();g.moveTo(0,-2);g.lineTo(0,-54);g.strokeStyle='rgba(242,220,140,'+(.3+.4*i)+')';g.lineWidth=.8;g.stroke();g.restore();
  }
  function frame(t){
    var L=t/1000*.9; // luz que gira
    g.clearRect(0,0,S,S);g.save();g.translate(S*.5,S*.52);g.scale(.95,.95);
    g.lineWidth=3;g.strokeStyle=rgb(ramp(.5+.4*Math.max(0,Math.cos(2.3-L)),goldD,goldM,goldL));g.lineCap='round';
    g.beginPath();g.moveTo(8,70);g.quadraticCurveTo(20,95,48,112);g.stroke();
    leaf(30,100,-2.2,L);leaf(36,106,-.95,L);leaf(18,88,2.55,L);
    for(var k=0;k<5;k++)petal(k*Math.PI*2/5,L-1.57,t);
    var cg=g.createRadialGradient(-3,-4,1,0,0,14);cg.addColorStop(0,'#fff6c8');cg.addColorStop(.5,'#c9a234');cg.addColorStop(1,'#8a6d1a');
    g.beginPath();g.arc(0,0,12,0,6.283);g.fillStyle=cg;g.fill();
    for(var s=0;s<9;s++){var a=s*.698+L*.12,r=22+(s%2)*6,x=Math.cos(a)*r,y=Math.sin(a)*r,lit=Math.max(0,Math.cos(a-L))*.7+.3;
      g.beginPath();g.moveTo(Math.cos(a)*10,Math.sin(a)*10);g.lineTo(x,y);g.lineWidth=1;g.strokeStyle='rgba(138,109,26,.8)';g.stroke();
      g.beginPath();g.arc(x,y,2.4,0,6.283);g.fillStyle=rgb(ramp(lit,goldD,goldM,goldL));g.fill()}
    g.restore();
    cs.forEach(function(c){if(vis.has(c)){var x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);x.drawImage(off,0,0,c.width,c.height)}});
  }
  function loop(t){raf=0;if(!vis.size||document.hidden)return;frame(t);raf=requestAnimationFrame(loop)}
  function go(){if(!raf&&vis.size&&!document.hidden&&!reduce)raf=requestAnimationFrame(loop)}
  if(reduce){cs.forEach(function(c){vis.add(c)});frame(2200);return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?vis.add(e.target):vis.delete(e.target)});go()},{rootMargin:'80px'});
  cs.forEach(function(c){io.observe(c)});document.addEventListener('visibilitychange',function(){go()});
}
