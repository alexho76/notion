/* LIFE, the hours: Station and Blade by day, at sunset and at night. s.dataset.hr = d, u (sunrise and sunset) or n; only the layers of that hour exist on screen */
{const{ART:A,ON,EACH,run,pic,dust,gl,shoot,hang,mix,W}=LIFE,OR=[255,146,96],RO=[255,120,132],SU=[255,206,96],rgb=c=>`rgb(${c.map(v=>v|0)})`,
 hr=(k,h)=>`<g class="hq hq${k}">${h}</g>`,
 grad=(x,X,Y,w,h,K,v=1)=>{const g=v?x.createLinearGradient(0,Y,0,Y+h):x.createLinearGradient(X,0,X+w,0);K.forEach(([k,c,a=1])=>g.addColorStop(k,`rgba(${c.map(v=>v|0)},${a})`));x.fillStyle=g;x.fillRect(X,Y,w,h)};
 {const f=EACH.clock;EACH.clock=s=>{f&&f(s);const F=s.dataset.face;if(F!=='city'){const h=now().h,[a,b]=F==='station'?[7,19]:[8,20];s.dataset.hr=h<5||h>=b?'n':h<a||h>=17?'u':'d'}};
 EACH.countdown=s=>{const h=now().h,f=P.get('mode');s.dataset.hr=f!=='night'&&(h>=5&&h<7||h>=17&&h<20)?'u':s.dataset.day==='1'?'d':'n'}}

 /* ---------- STATION ---------- the sky out of the train window */
 A.hsd=[-900,60,2800,300,.8,(x,C,t)=>{grad(x,-900,60,2800,300,[[0,mix(C.p,C.b,.45)],[.7,mix(C.l,W,.45)],[1,W]]);t.glow(700,150,260,mix(W,SU,.5),.9);x.fillStyle=rgb(mix(W,SU,.3));x.beginPath();x.arc(700,150,44,0,7);x.fill()}];
 A.hsc=[-700,66,1600,270,1,(x,C,t)=>t.heap(-700,66,1600,270,[[-520,250,320,120],[-120,180,220,70],[240,270,380,150],[640,190,240,80]],{top:W,low:mix(C.p,C.l,.45),q:1})];
 A.hsu=[-900,60,2800,300,.8,(x,C,t)=>{grad(x,-900,60,2800,300,[[0,mix(C.i,C.p,.5)],[.35,mix(C.p,RO,.7)],[.7,OR],[1,mix(SU,W,.3)]]);t.glow(700,216,420,SU,.8);x.fillStyle=rgb(mix(W,SU,.45));x.beginPath();x.arc(700,216,66,0,7);x.fill()}];
 A.hsv=[-700,66,1600,270,.9,(x,C,t)=>t.clouds(-700,66,1600,270,{s:420,thr:v=>.47,top:SU,low:mix(RO,C.p,.35),a:.9,ly:1,q:.8,soft:.2,flat:5})];
 A.hsn=[-900,60,2800,300,1,(x,C,t)=>{grad(x,-900,60,2800,300,[[0,mix(C.k,[0,0,0],.25)],[.75,C.n],[1,mix(C.n,C.h,.35)]]);t.stars(620,-900,62,2800,210,C,.05);t.glow(700,160,170,C.l,.6);t.moon(700,160,46,C)}];
 /* the windows of the train outside: what is behind them */
 const WX=[-1384,-1096,-772,-484,-12,276,748,1036,1508,1796];
 const wins=(x,f)=>WX.forEach(X=>{x.save();x.beginPath();x.rect(X,138,104,112);x.rect(X+112,138,104,112);x.clip();f(X);x.restore()});
 A.hpd=[-1500,-160,3700,900,.6,(x,C,t)=>{wins(x,X=>{grad(x,X,138,216,112,[[0,mix(C.p,C.b,.4),.9],[1,W,.95]]);t.oval(X+60,232,90,26,W,1);t.oval(X+170,214,70,20,W,.9)});x.globalCompositeOperation='lighter';const w=mix(W,SU,.4);
  t.once(9,t=>{[-900,-430,40,420,900,1400].forEach((X,i)=>t.beam(X-120,-160,X+330,600,34+i%3*18,70+i%2*50,w,.5,0))});t.oval(400,520,1500,70,W,.5);t.once(3,t=>{for(let i=0;i<12;i++){const X=-1300+i*290;t.poly([[X,436],[X+120,436],[X+196,560],[X+44,560]],mix(W,SU,.7),.6)}})}];
 A.hpu=[-1500,-160,3700,900,.6,(x,C,t)=>{grad(x,-1500,-160,3700,900,[[0,mix(C.i,RO,.3),.3],[.5,OR,.3],[1,RO,.42]]);wins(x,X=>{grad(x,X,138,216,112,[[0,mix(C.p,RO,.6),.95],[.7,OR,.98],[1,SU,1]]);t.glow(X+150,226,60,mix(W,SU,.4),1)});x.globalCompositeOperation='lighter';
  t.once(9,t=>{[-700,-180,340,830,1400].forEach((X,i)=>t.beam(X+420,60,X-260,620,16+i%3*10,60+i%2*36,mix(OR,SU,.5),.62,0))});t.once(4,t=>{for(let i=0;i<12;i++){const X=-1300+i*290;t.poly([[X,434],[X+90,434],[X-60,570],[X-230,570]],mix(OR,SU,.6),.6)}});t.oval(420,440,1500,34,SU,.5)}];
 A.hpn=[-1500,-160,3700,900,.6,(x,C,t)=>{grad(x,-1500,-160,3700,900,[[0,C.k,.35],[.3,C.k,.5],[.62,C.k,.55],[1,C.k,.78]]);wins(x,X=>{grad(x,X,138,216,112,[[0,mix(W,SU,.55),.95],[1,mix(SU,OR,.3),.85]]);t.glow(X+60,150,70,W,.8);t.glow(X+170,150,70,W,.8)});x.globalCompositeOperation='lighter';
  WX.forEach(X=>{t.oval(X+108,196,170,110,mix(SU,OR,.2),.4);t.once(5,t=>t.poly([[X,440],[X+216,440],[X+190,600],[X-60,600]],mix(SU,W,.3),.34))});t.oval(930,500,200,60,C.h,.6);t.oval(930,300,150,170,mix(C.l,W,.4),.5)}];
 /* and the inside of the carriage: sun on the floor, a red evening, or lamps over a dark city */
 A.hid=[-900,60,2900,640,.6,(x,C,t)=>{x.globalCompositeOperation='lighter';const w=mix(W,SU,.55);t.once(9,t=>{for(let i=0;i<7;i++){const X=-860+i*430;t.beam(X+30,124,X+260,640,60,110,w,.42,0);t.beam(X+225,124,X+455,640,60,110,w,.42,0)}});grad(x,-900,340,2900,120,[[0,SU,.02],[1,SU,.16]])}];
 A.hiu=[-900,60,2900,640,.6,(x,C,t)=>{grad(x,-900,60,2900,640,[[0,mix(C.p,RO,.6),.32],[.5,OR,.34],[.62,OR,.5],[1,RO,.55]]);x.globalCompositeOperation='lighter';t.once(8,t=>{for(let i=0;i<8;i++){const X=-860+i*430;t.beam(X+90,124,X-240,640,50,90,mix(OR,SU,.6),.6,0);t.beam(X+285,124,X-45,640,50,90,mix(OR,SU,.6),.5,0)}})}];
 A.hin=[-900,-60,2900,760,.6,(x,C,t)=>{grad(x,-900,340,2900,360,[[0,C.k,.3],[.3,C.k,.42],[1,C.k,.62]]);x.globalCompositeOperation='lighter';for(let i=0;i<7;i++){const X=-850+i*430+130;t.oval(X,30,230,70,W,.8);t.once(8,t=>t.beam(X,36,X,640,120,210,mix(W,SU,.45),.2,0));t.oval(X,560,190,46,mix(W,SU,.4),.75)}}];
 const f0=ON['clock-station'];ON['clock-station']=s=>{f0(s);
  hang(s,'.stc1','before',hr('d',pic('hsd')+run('hsc',2,120))+hr('u',pic('hsu')+run('hsv',2,150))+hr('n',pic('hsn')+gl(12,[-100,80,1200,120],12,'wbh',4)+shoot(1050,60,380,230,1.6,13,3)));
  const F=s.querySelector('.sta');if(F){hang(s,F.children[1],'after',hr('n',''));/* over the train and the platform, under the birds' feet and the open door */hang(s,F.querySelector('.stpg'),'before',hr('d',pic('hpd','lfb','--a:.82;--o:1;--d:6s'))+hr('u',pic('hpu','lfb','--a:.85;--o:1;--d:6s'))+hr('n',pic('hpn')));/* the people waiting stand in the light, not behind it */F.insertBefore(F.querySelector('.strh'),F.querySelector('.stpg'))}
  hang(s,'.sti .std2','before',hr('d',pic('hid','lfb','--a:.6;--o:1;--d:2.3s'))+hr('u',pic('hiu','lfb','--a:.75;--o:1;--d:2.3s'))+hr('n',pic('hin','lfb','--a:.85;--o:1;--d:3s')));
  /* lamps, neon on the floor and drifting stars belong to the dark hours */
  s.querySelectorAll('[data-lf=stl],[data-lf=sts]').forEach(e=>e.classList.add('hqx'))};

 /* ---------- BLADE ---------- the sushi bar: paper windows let the sun in, at night the lanterns do the work */
 const shoji=(t,X,Y,w,h,sk,c,a)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){const x0=X+i*(w+4)+j*sk,y=Y+j*(h+4);t.poly([[x0,y],[x0+w,y],[x0+w+sk*h/(h+4),y+h],[x0+sk*h/(h+4),y+h]],c,a)}};
 A.hbd=[-600,0,1700,260,1,(x,C,t)=>{grad(x,-600,0,1700,260,[[0,mix(W,SU,.18),.62],[.55,mix(C.l,W,.5),.5],[1,W,.12]]);x.globalCompositeOperation='lighter';t.once(1.2,t=>{for(let k=-2;k<5;k++)shoji(t,-10+k*232,58,30,21,13,mix(W,SU,.55),.62)});t.once(9,t=>{for(let k=-3;k<6;k++)t.beam(-60+k*170,0,130+k*170,250,18,52,mix(W,SU,.35),.5,0)})}];
 A.hbu=[-600,0,1700,260,1,(x,C,t)=>{grad(x,-600,0,1700,260,[[0,mix(C.p,RO,.6),.55],[.5,OR,.6],[1,SU,.35]]);x.globalCompositeOperation='lighter';t.once(1.4,t=>{for(let k=-2;k<5;k++)shoji(t,40+k*232,74,34,17,-22,SU,.6)});t.once(8,t=>{for(let k=-3;k<6;k++)t.beam(170+k*190,20,-90+k*190,240,10,44,mix(OR,SU,.5),.55,0)})}];
 A.hbn=[-600,0,1700,260,.6,(x,C,t)=>grad(x,-600,0,1700,260,[[0,C.k,.72],[.6,C.k,.5],[1,C.k,.62]])];
 /* the same light on the counter */
 A.hcd=[-600,234,1700,220,1,(x,C,t)=>{x.globalCompositeOperation='lighter';t.once(1.6,t=>{for(let k=-3;k<6;k++)for(let i=0;i<3;i++){const X=-40+k*190+i*40;t.poly([[X,262],[X+34,262],[X+62,320],[X+28,320]],mix(C.l,SU,.4),.42)}});t.oval(220,247,900,12,W,.8)}];
 A.hcu=[-600,234,1700,220,.8,(x,C,t)=>{grad(x,-600,234,1700,26,[[0,OR,.5],[1,RO,.45]]);x.globalCompositeOperation='lighter';t.once(2,t=>{for(let k=-3;k<6;k++)for(let i=0;i<3;i++){const X=60+k*190+i*36;t.poly([[X,262],[X+28,262],[X-30,330],[X-58,330]],OR,.5)}})}];
 A.hcn=[-600,234,1700,220,.8,(x,C,t)=>{grad(x,-600,234,1700,220,[[0,C.k,.4],[.12,C.k,.45],[1,C.k,.75]]);x.globalCompositeOperation='lighter';[-420,-150,250,560,830].forEach(X=>{t.oval(X,244,150,16,mix(SU,W,.3),.95);t.oval(X,266,120,60,mix(SU,OR,.5),.4)})}];
 const f1=ON['clock-blade'];ON['clock-blade']=s=>{
  hang(s,'.bwl .bln','before',hr('d',pic('hbd','lfb','--a:.8;--o:1;--d:7s'))+hr('u',pic('hbu','lfb','--a:.85;--o:1;--d:6s'))+hr('n',pic('hbn')));f1(s);
  const b=s.querySelector('.bct');if(b)hang(s,b.children[3],'after',hr('d',pic('hcd','lfb','--a:.7;--o:1;--d:7s'))+hr('u',pic('hcu','lfb','--a:.7;--o:1;--d:6s'))+hr('n',pic('hcn','lfb','--a:.8;--o:1;--d:3.6s')))}

 /* ---------- the other places at sunset ---------- */
 const fire=(x,X,Y,w,h,C)=>grad(x,X,Y,w,h,[[0,mix(C.i,C.p,.45)],[.38,mix(C.p,RO,.65)],[.68,OR],[1,mix(SU,W,.35)]]);
 /* LEBLANC: the last sun falls through the blinds, low and red, while the lamps go on */
 A.lbo=[-460,-10,1360,280,1.2,(x,C,t)=>{grad(x,-460,-10,1360,280,[[0,OR,.12],[.6,OR,.3],[1,RO,.4]]);x.globalCompositeOperation='lighter';for(const X of[-330,110,560]){t.beam(X+330,20,X-60,250,40,110,OR,.45,16);t.once(1.3,t=>{for(let k=0;k<6;k++){const y=46+k*14;t.poly([[X-k*9,y+13],[X+92-k*9,y],[X+92-k*9,y+8],[X-k*9,y+21]],mix(OR,SU,.35),.62);t.poly([[X+102-k*9,y-1],[X+190-k*9,y-13],[X+190-k*9,y-5],[X+102-k*9,y+7]],mix(OR,SU,.35),.55)}})}}];
 const f2=ON['clock-cafe'];ON['clock-cafe']=s=>{f2(s);hang(s,'.lbsj','before',hr('u',pic('lbo','lfb','--a:.75;--o:1;--d:6s')))};
 /* SHIBUYA: the sun goes down at the end of the street, and every person throws a long way of light behind them */
 A.sbh=[-1100,-560,3400,1000,.25,(x,C,t)=>{fire(x,-1100,-560,3400,1000,C);t.glow(760,360,620,SU,.75)}];
 A.sbi=[-1100,-300,1700,560,.8,(x,C,t)=>t.clouds(-1100,-300,1700,560,{s:560,thr:v=>.46,top:mix(SU,OR,.3),low:mix(RO,C.p,.45),a:.95,ly:1,q:.7,soft:.2,flat:4})];
 A.sbj=[-600,60,2400,1500,.5,(x,C,t)=>{grad(x,-600,60,2400,1500,[[0,OR,.1],[.22,OR,.42],[.27,OR,.5],[.5,RO,.3],[1,RO,.22]]);x.globalCompositeOperation='lighter';t.glow(720,390,460,mix(SU,W,.2),.8);t.oval(720,425,900,36,SU,.9);t.once(8,t=>{for(let i=0;i<11;i++)t.beam(720+i*12-60,415,-520+i*250,840,10,46+i%3*26,mix(OR,SU,.6),.62,0)})}];
 const f3=ON['clock-shibuya'];ON['clock-shibuya']=s=>{const a=s.querySelector('.shn').firstElementChild;hang(s,a,'after',`<g transform="translate(0 36)">${hr('u',pic('sbj','lfb','--a:.68;--o:.88;--d:6s'))}</g>`);f3(s);hang(s,'.pcd','before',hr('u',pic('sbh')+run('sbi',2,240)))};
 /* COUNTDOWN: at five o'clock and at six in the morning he runs through a red sky. By day there is gold in the air between the houses */
 A.cdh=[-900,-260,2300,480,.4,(x,C,t)=>{fire(x,-900,-260,2300,440,C);t.glow(182,96,330,SU,.8)}];
 A.cdi=[-620,-120,900,270,1.1,(x,C,t)=>t.clouds(-620,-120,900,270,{s:300,thr:v=>.47,top:mix(SU,OR,.35),low:mix(RO,C.p,.5),a:.9,ly:1,q:1,soft:.2,flat:4.5})];
 A.cdo=[-20,-124,404,404,2,(x,C,t)=>{x.globalCompositeOperation='lighter';t.glow(182,78,200,SU,.8);x.globalCompositeOperation='source-over';const g=x.createLinearGradient(0,6,0,150);g.addColorStop(0,rgb(mix(W,SU,.35)));g.addColorStop(.5,rgb(SU));g.addColorStop(1,rgb([255,120,84]));x.fillStyle=g;x.beginPath();x.arc(182,78,72,0,7);x.fill()}];
 A.cdj=[-900,60,2300,240,.5,(x,C,t)=>{grad(x,-900,60,2300,240,[[0,OR,0],[.38,OR,.5],[.5,RO,.3],[.68,mix(RO,C.p,.6),.1],[1,C.p,0]]);x.globalCompositeOperation='lighter';t.oval(182,150,420,46,SU,.7)}];
 A.cdg=[-900,60,2300,240,.5,(x,C,t)=>{grad(x,-900,60,2300,240,[[0,mix(C.l,SU,.3),0],[.36,mix(C.l,SU,.35),.62],[.55,mix(C.p,C.l,.4),.5],[.8,C.p,.12],[1,C.p,0]]);x.globalCompositeOperation='lighter';t.oval(182,142,380,40,SU,.5)}];
 A.cr3=[-760,-60,2000,330,.45,(x,C,t)=>{const r=t.r;for(let i=0;i<9;i++)t.oval(-700+i*240+r()*60,172+r()*14,270,90+r()*45,[OR,RO,SU][i%3],.85)}];
 const f4=ON.countdown;ON.countdown=s=>{hang(s,'.cb0','after',hr('u',pic('cdh')+run('cdi',2,150)));hang(s,'.cmo','after',hr('u',pic('cdo')));hang(s,'.cpn','after',hr('d',pic('cdg'))+hr('u',pic('cdj','lfb','--a:.8;--o:1;--d:5s')));hang(s,'.cy3','after',hr('u',pic('cr3')));f4(s)};
 /* WEATHER: the real sunset of today, to the minute. The clouds over the roof burn, and the houses catch the last light */
 A.wxu=[-900,-420,2300,640,.5,(x,C,t)=>{fire(x,-900,-420,2300,640,C);t.glow(268,120,380,SU,.85)}];
 A.wxw=[-900,-160,1500,330,.9,(x,C,t)=>t.clouds(-900,-160,1500,330,{s:500,thr:v=>.46,top:mix(SU,OR,.3),low:mix(RO,C.p,.45),a:.95,ly:1,q:.8,soft:.2,flat:4})];
 A.wxz=[-900,60,2300,200,.5,(x,C,t)=>{grad(x,-900,60,2300,200,[[0,OR,.05],[.35,OR,.46],[1,RO,.4]]);x.globalCompositeOperation='lighter';t.oval(268,120,360,60,SU,.6)}];
 const f5=ON.weather;ON.weather=s=>{hang(s,'.wsk2','after',hr('u',pic('wxu')+run('wxw',2,190)));f5(s);const a=s.querySelector('.wsk2').nextElementSibling,b=a.nextElementSibling;/* the painted sky of the day lies first, the burning one over it */if(b&&b.classList.contains('lf')&&b.querySelector('.hqu'))0;else if(a.querySelector('.hqu')&&b)b.after(a);hang(s,'.wst2','before','<rect class="wxnk" x="-2000" y="-2000" width="5000" height="4000"/>');hang(s,'.wrof','before',hr('u',pic('wxz','lfb','--a:.8;--o:1;--d:6s')))}

 /* SEMESTER: hover and the bus puts its headlights on. The end of the tunnel comes closer and its lights shoot past */
 A.smh=[-400,-400,1740,1100,.4,(x,C,t)=>{x.globalCompositeOperation='lighter';t.oval(470,151,330,250,mix(C.y,C.h,.4),.6);t.oval(470,151,120,92,W,.9);t.once(4,t=>{for(let i=0;i<16;i++){const a=i/16*6.283+.12;t.beam(470+Math.cos(a)*50,151+Math.sin(a)*40,470+Math.cos(a)*760,151+Math.sin(a)*600,3,44,i%2?mix(C.y,W,.4):C.h,.34,0)}})}];
 const f6=ON.semester;ON.semester=s=>{hang(s,'.mtun','after',`<g class="lfin"><g class="lf-k">${pic('smh','lfb','--a:.24;--o:.36;--d:3s')}</g></g>`);f6(s)}
 /* MUSIC: in the wide size the top of the room is cut off, so the sound wave hangs lower there */
 EACH.music=s=>{const w=s.clientWidth/(s.clientHeight||1)>2.2?1:0;if(+s.dataset.wd!==w)s.dataset.wd=w}}
