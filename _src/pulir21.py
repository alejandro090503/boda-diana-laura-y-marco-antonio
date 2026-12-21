p='index.html'; s=open(p,encoding='utf8').read(); i=s.rindex('</style>')
css='''
/* 21-dic · portada sin línea: todo el hero se desvanece a transparente sobre el mismo papel */
html,html body{background:#fbf7f3!important}
html body .hero::after{content:none!important}
html body .hero{overflow:visible!important}
html body .hero .hero-bg-wrap,html body .hero .hero-bg-overlay,html body .hero>canvas,html body .hero .lp-niebla{bottom:0;--m:linear-gradient(to bottom,#000 0,#000 66%,rgba(0,0,0,.94) 71%,rgba(0,0,0,.78) 77%,rgba(0,0,0,.52) 84%,rgba(0,0,0,.25) 90%,rgba(0,0,0,.08) 95%,transparent 100%);-webkit-mask-image:var(--m)!important;mask-image:var(--m)!important}
html body .hero .hero-bg-overlay{background:linear-gradient(to bottom,rgba(28,28,20,.34) 0%,rgba(28,28,20,0) 18%,rgba(63,82,34,0) 26%,rgba(63,82,34,.5) 44%,rgba(63,82,34,.84) 66%,rgba(63,82,34,.84) 100%)!important}
html body .hero{padding-bottom:180px!important}
html body .hero-date,html body .hero-date span{color:#fff!important;text-shadow:0 0 10px rgba(40,52,20,.75),0 1px 3px rgba(40,52,20,.6)}
html body .hero-place{color:#fff!important;font-weight:600;text-shadow:0 0 10px rgba(40,52,20,.8),0 1px 3px rgba(40,52,20,.6)}
html body .hero-date{margin-top:30px!important}html body .hero-place{margin-top:16px!important}
html body .soft-photo img{--m:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,rgba(0,0,0,.8) 72%,rgba(0,0,0,.4) 84%,rgba(0,0,0,.12) 93%,transparent 100%);-webkit-mask-image:var(--m)!important;mask-image:var(--m)!important}
html body .soft-photo{width:min(480px,92vw);margin-left:50%;transform:translateX(-50%)}
'''
s=s[:i]+css+s[i:]; open(p,'w',encoding='utf8',newline='\n').write(s)
