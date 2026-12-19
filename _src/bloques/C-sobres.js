// INSERTAR: dentro del <script> principal (gsap cargado), al final.
(function(){
  var env=document.getElementById('sb-env'),rain=document.getElementById('sb-rain'),
      hint=document.getElementById('sb-hint'),msg=document.getElementById('sb-msg');
  if(!env||!rain||!window.gsap)return;
  var sec=rain.parentNode,landed=false,live=0,vis=false,open=false,timer=null,MAX=22,breathe;
  function setOpen(v){
    open=v;env.classList.toggle('is-open',v);msg.classList.toggle('is-open',v);
    env.setAttribute('aria-expanded',v);env.setAttribute('aria-label',v?'Cerrar sobre':'Abrir sobre');
    hint.textContent=v?'Toca para cerrar':'Toca para abrir';
  }
  function land(){
    if(landed)return;landed=true;gsap.killTweensOf(env);
    gsap.fromTo(env,{y:-360,opacity:0,rotation:-6},{y:0,opacity:1,rotation:0,duration:1.1,ease:'bounce.out',onComplete:function(){
      breathe=gsap.to(env,{scale:1.025,duration:1.8,yoyo:true,repeat:-1,ease:'sine.inOut'});
    }});
  }
  function toggle(){
    if(!landed){gsap.killTweensOf(env);gsap.set(env,{y:0,opacity:1,rotation:0});landed=true;
      breathe=gsap.to(env,{scale:1.025,duration:1.8,yoyo:true,repeat:-1,ease:'sine.inOut'});setOpen(true);return;}
    setOpen(!open);
  }
  env.addEventListener('click',toggle);
  hint.addEventListener('click',toggle);hint.style.cursor='pointer';
  gsap.set(env,{opacity:0});
  function drop(){
    if(!vis||live>=MAX)return;
    var d=[14,24,38][Math.floor(Math.random()*3)],e=document.createElement('div');
    e.className='sb-mini';e.style.width=d+'px';e.style.height=(d*.68)+'px';
    e.style.opacity=(d<20?.45:d<30?.7:.95);
    rain.appendChild(e);live++;
    var W=sec.clientWidth,H=sec.clientHeight,x=Math.random()*(W-d);
    gsap.fromTo(e,{x:x,y:-60,rotation:Math.random()*40-20},{x:x+(Math.random()*60-30),y:H+60,rotation:Math.random()*160-80,
      duration:(d>30?5:d>20?7:9)+Math.random()*3,ease:'none',onComplete:function(){e.remove();live--}});
  }
  function start(){if(!timer)timer=setInterval(drop,420)}
  function stop(){clearInterval(timer);timer=null}
  new IntersectionObserver(function(en){
    vis=en[0].isIntersecting;vis?start():stop();
  },{threshold:.05}).observe(sec);
  new IntersectionObserver(function(en){
    if(en[0].isIntersecting&&en[0].intersectionRatio>=.6)land();
  },{threshold:[.6]}).observe(env);
})();
