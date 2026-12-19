// INSERTAR: dentro del <script> principal (gsap ya cargado), al final.
(function(){
  var stage=document.getElementById('gx-stage'),ring=document.getElementById('gx-ring');
  if(!stage||!ring||!window.gsap)return;
  var items=[].slice.call(ring.querySelectorAll('.gx-item')),n=items.length,step=360/n;
  var ang=0,vel=0,auto=-0.12,drag=false,lastX=0,moved=0,vis=false,openedAt=0;
  var lb=document.getElementById('gx-lb'),lbImg=lb.querySelector('img');
  new IntersectionObserver(function(e){vis=e[0].isIntersecting},{threshold:.05}).observe(stage);
  function paint(){
    ring.style.transform='translateZ(-'+(items[0].offsetWidth*1.72)+'px) rotateY('+ang+'deg)';
    for(var i=0;i<n;i++){
      var a=((ang+i*step)%360+360)%360, c=Math.cos(a*Math.PI/180);
      items[i].style.filter='brightness('+(0.55+0.45*(c+1)/2).toFixed(3)+')';
    }
  }
  gsap.ticker.add(function(){
    if(!vis)return;
    if(!drag){ vel*=0.95; if(Math.abs(vel)<0.02)vel=0; ang+=auto+vel; }
    paint();
  });
  stage.addEventListener('pointerdown',function(e){drag=true;moved=0;lastX=e.clientX;vel=0;stage.classList.add('is-drag')});
  window.addEventListener('pointermove',function(e){
    if(!drag)return;var dx=e.clientX-lastX;lastX=e.clientX;moved+=Math.abs(dx);ang+=dx*0.35;vel=dx*0.35;
  });
  function up(){if(!drag)return;drag=false;stage.classList.remove('is-drag');}
  window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);
  items.forEach(function(it){it.addEventListener('click',function(){
    if(moved>6)return;
    lbImg.src=it.getAttribute('data-src');lb.hidden=false;openedAt=Date.now();
  })});
  lb.addEventListener('click',function(){ if(Date.now()-openedAt<400)return; lb.hidden=true; });
  paint();
})();
