/* UNITS: Chihaya reads your units. A list on the left, and she holds up the tarot card of the one you point at.
   Click a unit to open its Notion page, or MOODLE beside it. It opens on the semester you are in, or the next one during a break. Set up once a year in the cog:
   SEM 1
   ENG1005 | Engineering Mathematics / Eng Maths | link to the Notion page | link to Moodle        (the part after the slash is the short name) */
const UNIT0=`SEM 1
ENG1005 | Engineering Mathematics / Eng Maths
ENG1014 | Engineering Numerical Analysis / Numerical Analysis
ENG1013 | Engineering Smart Systems / Smart Systems
ENG1012 | Engineering for People and Planet / People & Planet
SEM 2
ENG1011 | Engineering Methods / Eng Methods
ENG2005 | Advanced Engineering Mathematics / Adv Eng Maths
ECE2191 | Probability and AI for Engineers / Probability & AI
ENG1021 | Spatial Communication in Engineering / Spatial Communication`;
const http=u=>/^https?:\/\//i.test(u||'')?u:'';
/* groups of units. No SEM lines means one group and no tabs */
const parseN=t=>{const G=[];let g=null;t.split(/\r?\n/).map(l=>l.trim()).filter(Boolean).forEach(l=>{const h=l.match(/^sem(?:ester)?\s*(\d)\s*:?$/i);if(h){G.push(g={s:+h[1],u:[]});return}
 const[c,n,u,m]=l.split('|').map(x=>x.trim());if(!c)return;if(!g)G.push(g={s:0,u:[]});const[f,q]=(n||'').split(/\s+\/\s+/);if(g.u.length<6)g.u.push({c,n:f||'',q:q||f||c,u:http(u),m:http(m)})});return G.filter(x=>x.u.length)};
/* one straight-edged sign per subject area, picked from the unit code */
const UIC={gear:()=>'<path fill-rule="evenodd" d="M32.8 -8.8L48.3 -8.5L48.3 8.5L32.8 8.8L29.4 17.0L40.1 28.1L28.1 40.1L17.0 29.4L8.8 32.8L8.5 48.3L-8.5 48.3L-8.8 32.8L-17.0 29.4L-28.1 40.1L-40.1 28.1L-29.4 17.0L-32.8 8.8L-48.3 8.5L-48.3 -8.5L-32.8 -8.8L-29.4 -17.0L-40.1 -28.1L-28.1 -40.1L-17.0 -29.4L-8.8 -32.8L-8.5 -48.3L8.5 -48.3L8.8 -32.8L17.0 -29.4L28.1 -40.1L40.1 -28.1L29.4 -17.0ZM-15 -6L-6 -15H6L15 -6V6L6 15H-6L-15 6Z"/>',
 sum:()=>'<path d="M-32 -42H32V-16H20V-26H-8L14 0-8 26H20V16H32V42H-32V30L-6 0-32 -30Z"/>',
 code:()=>'<path d="M-22 -30L-52 0-22 30-11 19-30 0-11 -19ZM22 -30L52 0 22 30 11 19 30 0 11 -19ZM4 -40L15 -38-4 40-15 38Z"/>',
 bolt:()=>'<path d="M12 -50L-30 8H-5L-13 50 30 -12H5Z"/>',
 flask:()=>'<path fill-rule="evenodd" d="M-17 -46H17V-35H12V-13L38 36 31 45H-31L-38 36-12 -13V-35H-17ZM-13 12L-23 32H23L13 12Z"/>',
 bars:()=>'<path d="M-42 42V8H-22V42ZM-12 42V-18H8V42ZM18 42V-44H38V42Z"/>',
 star:()=>`<polygon points="${star(0,0,5,48,20)}"/>`};
Object.assign(UIC,{
 curve:()=>'<path d="M-46 -46H-36V36H46V46H-46Z"/><path d="M-28 22L-12 -8 4 6 26 -36 36 -30 8 26 -10 11 -19 28Z"/>',
 chip:()=>`<path fill-rule="evenodd" d="M-30 -30H30V30H-30ZM-19 -19V19H19V-19Z"/><path d="M-10 -10H10V10H-10Z"/><path d="${[-20,-4,12].map(k=>`M${k} -48h8v14h-8zM${k} 34h8v14h-8zM-48 ${k}h14v8h-14zM34 ${k}h14v8h-14z`).join('')}"/>`,
 leaf:()=>'<path fill-rule="evenodd" d="M40 -46L-8 -38 -36 -12 -38 14 -26 28 -46 46 -38 52 -17 34 8 36 32 14 42 -16ZM18 -22L-14 20 -22 14Z"/>',
 integ:()=>'<path d="M34 -40L24 -52 6 -50 -4 -34 -10 24 -16 36 -24 34 -28 26 -38 32 -28 48 -10 50 2 36 8 -26 13 -38 21 -40 26 -32Z"/>',
 dice:()=>'<path fill-rule="evenodd" d="M0 -48L42 -25V25L0 48 -42 25V-25ZM0 -36L-29 -20 0 -4 29 -20ZM-33 -11V19L-5 35V5ZM33 -11V19L5 35V5Z"/><path d="M0 -27L12 -20 0 -13 -12 -20ZM-24 2L-15 7V17L-24 12ZM16 -2L24 -6V4L16 9ZM14 20L22 16V25L14 30Z"/>',
 cube:()=>'<path d="M0 -50L10 -44 6 -26 44 40 34 48 16 18H-16L-34 48 -44 40 -6 -26 -10 -44ZM0 -12L-10 7H10Z" fill-rule="evenodd"/>'});
/* the picture on the card: from the name first, then from the code */
const uic=u=>{const n=(u.n+' '+u.q).toLowerCase(),t=[[/adv.*math|calculus/,'integ'],[/probab|statist|\bai\b/,'dice'],[/math|algebra/,'sum'],[/numerical|analysis/,'curve'],[/smart|electr|circuit/,'chip'],[/planet|people|environ|sustain/,'leaf'],[/spatial|draw|design|communicat/,'cube'],[/program|software|comput/,'code'],[/physic/,'bolt'],[/chem/,'flask'],[/method/,'gear']].find(x=>x[0].test(n));
 return UIC[t?t[1]:({ENG:'gear',MEC:'gear',CIV:'gear',TRC:'gear',MAE:'gear',MTH:'sum',MAT:'sum',ETC:'sum',STA:'sum',FIT:'code',PHS:'bolt',ECE:'bolt',CHM:'flask',CHE:'flask',BIO:'flask',ECC:'bars',ACC:'bars',BFC:'bars',MKC:'bars',MGC:'bars'})[u.c.slice(0,3).toUpperCase()]||'star']()};
const ROM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'];
const tarot=(u,k)=>`<div class="tar tbk"><svg viewBox="0 0 200 300"><polygon points="4,6 194,0 200,296 0,300" fill="#0b0810"/><polygon points="12,14 187,9 192,287 9,291" fill="#fff"/><polygon points="24,26 176,22 180,275 21,279" fill="var(--i)"/><path fill="#fff" d="M100 50L160 150 100 250 40 150ZM100 78L57 150 100 222 143 150Z" fill-rule="evenodd"/><polygon points="${star(100,150,8,34,14)}" fill="#fff"/></svg></div><div class="tar"><svg viewBox="0 0 200 300"><polygon points="4,6 194,0 200,296 0,300" fill="var(--rk)"/><polygon points="10,12 188,7 193,289 7,293" fill="#fff"/><polygon points="20,22 178,18 183,279 17,283" fill="var(--rk)"/><polygon class="tar1" points="${star(100,142,12,84,50,7)}" fill="var(--i)"/><polygon points="${star(100,142,12,67,49,7)}" fill="#fff"/><g transform="translate(100 142) scale(.72)" fill="var(--rk)">${uic(u)}</g><text x="100" y="54" text-anchor="middle">${ROM[k]}</text></svg><b class="tac">${esc(u.c)}</b></div>`;
/* the wheel printed on her dress: two rings, twelve spokes with beads, one long hand */
const CHW=(()=>{const R=(r,w)=>`<circle r="${r}" fill="none" stroke-width="${w}"/>`;return R(196,7)+R(128,5)+Array.from({length:12},(_,k)=>`<g class="cws" transform="rotate(${k*30})"><path d="M-2 -46L-3 -196H3L2 -46Z"/><path d="M0 -186L9 -168 0 -146 -9 -168Z"/><path d="M0 -214L6 -200H-6Z"/></g>`).join('')+'<path d="M-6 0L-3 -232 0 -250 3 -232 6 0ZM-8 0L0 226 8 0Z"/>'+Array.from({length:8},(_,k)=>`<path transform="rotate(${k*45+22.5})" d="M-8 -22L0 -40 8 -22Z"/>`).join('')})();
/* her pitch in Shinjuku: a table in front of a folded metal gate, the "tenants wanted" board behind her, cones and a barrier, the cinema down the street. Three shades only */
const USC=(()=>{let q=9;const r=()=>(q=(q*16807)%2147483647)/2147483647,B=(c,...p)=>`<polygon class="us${c}" points="${p.join(' ')}"/>`,R=(c,x,y,w,h)=>`<rect class="us${c}" x="${x}" y="${y}" width="${w}" height="${h}"/>`,L=(c,w,d)=>`<path class="ul${c}" stroke-width="${w}" d="${d}"/>`;
 const vend=(x,y,w=118,h=236)=>R(3,x,y,w,h)+R(1,x+9,y+12,w-18,h*.56)+Array.from({length:3},(_,a)=>Array.from({length:5},(_,b)=>R(b%3===a%3?3:2,x+16+b*(w-32)/5,y+20+a*42,(w-32)/5-5,28)).join('')).join('')+R(1,x+18,y+h*.76,w-36,24),
 board=(x,y,w,h,c)=>R(c,x,y,w,h)+R(1,x+5,y+5,w-10,h-10)+Array.from({length:Math.floor(h/(w+4))},(_,k)=>R(c,x+w*.28,y+14+k*(w+2),w*.44,w*.62)).join(''),
 cone=(x,y,z=1)=>`<g transform="translate(${x} ${y}) scale(${z})">${B(3,'-7,-92','7,-92','25,0','-25,0')}${B(1,'-12,-64','12,-64','16,-44','-16,-44')}${B(3,'-36,0','36,0','40,9','-40,9')}</g>`;
 /* far: the lit street, going on past both edges for wide embeds */
 let far=R(1,-2400,-1200,5800,1560);
 for(let k=0;k<10;k++){const x=1330+k*150,h=300+r()*220;far+=R(k%2?2:1,x,330-h,152,h+30);for(let a=0;a<8;a++)for(let b=0;b<3;b++)if(r()<.5)far+=R(3,x+18+b*44,330-h+22+a*50,26,28);if(k%2)far+=board(x-20,120-r()*60,36,170,3)}
 far+=B(2,'905,-40','1350,-70','1350,340','905,340')+Array.from({length:7},(_,k)=>R(3,922+k*60,12-k*3,44,58)).join('')+B(3,'880,96','1370,66','1370,150','880,164')+L(1,4,'M880 113L1370 84M880 147L1370 131')+`<g class="ubl">${Array.from({length:14},(_,k)=>`<circle class="us1" style="--n:${k%3}" cx="${898+k*34}" cy="${(129-k*1.55).toFixed(0)}" r="7"/>`).join('')}</g>`+Array.from({length:6},(_,k)=>R(k%2?1:3,930+k*70,196,40,120)).join('');
 /* near wall: shutters on the left, the gate, then concrete blocks up to the corner */
 let mid=R(2,-2400,-1200,3310,1560)+R(1,-2400,-1200,2830,1556);
 for(let y=-300;y<350;y+=19)mid+=R(2,-2400,y,2830,3);
 for(let k=0;k<8;k++){const x=-190-k*290;mid+=R(2,x,-1200,34,1560)+(k%2?vend(x+70,122):board(x+90,-30,58,310,3))+board(x-46,-60+k%3*40,42,220,3)}
 mid+=R(2,-26,-1200,30,1560)+R(2,268,-1200,34,1560)+vend(312,120);
 mid+=R(1,440,-1200,268,1556);for(let y=-300;y<360;y+=112)for(let x=440;x<700;x+=66)mid+=L(2,7,`M${x+4} ${y}L${x+62} ${y+112}M${x+62} ${y}L${x+4} ${y+112}`);for(let x=440;x<=704;x+=33)mid+=R(3,x,-1200,x%66?4:7,1556);
 for(let y=-298;y<340;y+=64)mid+=L(1,3,`M716 ${y}H910`);for(let x=790;x<900;x+=78)mid+=L(1,3,`M${x} -1200V356`);mid+=R(1,900,-1200,12,1560)+`<circle class="us1" cx="888" cy="232" r="15"/><circle class="us3" cx="885" cy="228" r="11"/>`;
 mid+=B(2,'-2400,352','3400,352','3400,1500','-2400,1500')+B(1,'-2400,352','3400,352','3400,360','-2400,360')+B(3,'880,378','3400,470','3400,494','860,384')+B(1,'-2400,404','440,404','440,412','-2400,412')+[-1600,-1100,-620,-200,120,360,980,1260,1640].map((x,k)=>L(1,3,`M${x} 356L${x+(x<500?-90:120)} 1500`)).join('');
 const sign=`<g transform="translate(872 118) rotate(-5)">${B(1,'-84,-58','90,-62','92,72','-80,74')}${B(3,'-78,-52','84,-56','84,8','-77,10')}${B(3,'-77,17','85,14','86,66','-74,68')}<text class="us1" x="4" y="-10" text-anchor="middle" font-size="27" textLength="146" lengthAdjust="spacingAndGlyphs">テナント募集</text>${R(1,-62,27,132,5)}${R(1,-50,40,78,14)}${R(1,38,40,30,14)}</g>`;
 const stripe=(x,y,X,Y,n)=>L(1,9,`M${x} ${y}L${X} ${Y}`)+`<path class="ul3" stroke-width="9" stroke-dasharray="${(Math.hypot(X-x,Y-y)/n/2).toFixed(1)}" d="M${x} ${y}L${X} ${Y}"/>`;
 const rail=(x,w,c=3)=>L(1,20,`M${x} 440V318Q${x} 300 ${x+18} 300H${x+w-18}Q${x+w} 300 ${x+w} 318V440M${x} 356H${x+w}`)+L(c,11,`M${x} 440V318Q${x} 300 ${x+18} 300H${x+w-18}Q${x+w} 300 ${x+w} 318V440M${x} 356H${x+w}`)+R(c,x-20,436,40,9)+R(c,x+w-20,436,40,9);
 const near=cone(892,414,1.05)+stripe(892,330,1130,316,9)+cone(1130,398,.95)+rail(946,150)+rail(1240,190)+rail(1500,190)+rail(-330,190)+rail(-640,190)+cone(-80,420)+cone(-420,424);return[far,mid,near,sign]})();
/* CHIHAYA MOVES. Every frame her outline points are bent together, so nothing slides like a cut-out: she breathes, tilts her head, blinks, looks at the pointer, and her hair lags behind.
   The numbers are places in the drawing (1380 x 1917). Chin 860, neck 980, elbow 170 1580, wrist 235 1120 */
const CHP=Object.fromEntries(Object.entries(CHI).map(([k,d])=>[k,[...d.matchAll(/([ML])(-?[\d.]+) (-?[\d.]+)|Z/g)].map(m=>m[1]?[m[1],+m[2],+m[3]]:['Z'])])),
 usm=(a,b,v)=>{v=Math.max(0,Math.min(1,(v-a)/(b-a)));return v*v*(3-2*v)},
 UEYE=[[585,588,88,70,608],[828,540,88,66,562]],
 bend=(x,y,q,arm,iris)=>{
  if(arm){const w=1-usm(1320,1600,y),c=w*q.dip;y=1580+(y-1580)*(1-.13*c);const a=w*(q.arm+.07*q.dip),X=x-170,Y=y-1580;x=170+X*Math.cos(a)-Y*Math.sin(a);y=1580+X*Math.sin(a)+Y*Math.cos(a)}
  else{for(const[ex,ey,rx,ry,to]of UEYE){const d=Math.hypot((x-ex)/rx,(y-ey)/ry);if(d<1.25)y=to+(y-to)*(1-.86*q.blink*(1-usm(.9,1.25,d)))}
   const f=Math.exp(-(((x-730)/250)**2+((y-610)/280)**2));x+=q.lx*20*f;y+=q.ly*13*f;if(iris){x+=q.lx*8;y+=q.ly*6}
   const hy=usm(520,860,y)*(1-usm(930,1045,y)),hx=Math.max(1-usm(470,600,x),usm(890,1010,x));x+=hx*hy*(q.sw+7*Math.sin(q.t*1.5-y*.007+(x>700?1.3:0)));
   const w=1-usm(800,1025,y),a=w*q.th,X=x-720,Y=y-985;x=720+X*Math.cos(a)-Y*Math.sin(a);y=985+X*Math.sin(a)+Y*Math.cos(a)}
  const u=Math.max(0,1917-y);return[x+(x-720)*.011*q.br*Math.exp(-(((y-1330)/300)**2))+u*q.lean,y-q.br*8*Math.min(1,u/650)]},
 bent=(k,q)=>{const arm=k==='arm'||k==='hand',ir=k==='iris';let d='';for(const c of CHP[k]){if(c.length<2){d+='Z';continue}const v=bend(c[1],c[2],q,arm,ir);d+=c[0]+v[0].toFixed(1)+' '+v[1].toFixed(1)}return d};
/* one loop runs her, the cards, the table and the wheel, so they always agree with each other */
const chiLive=(el,st,re)=>{
 const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,z=E=>E*E*(3-2*E),E=st.E={h:0,H:0,p:[],pv:[],sd:[],lx:0,ly:0,Lx:0,Ly:0,sw:0,sv:0,th:0,dip:0,flip:1,wv:16,nb:2,bl:1,lit:-1};let last=performance.now();
 const pose=()=>{const cards=el.querySelectorAll('.ucd'),N=cards.length;if(!N)return;while(E.p.length<N){const k=E.p.length;E.p.push(k===st.sel?1:0);E.pv[k]=0;E.sd[k]=k===st.sel?1:0}E.p.length=N};
 const q={t:0,br:0,th:0,lx:0,ly:0,sw:0,lean:0,arm:0,dip:0,blink:0};
 const draw=()=>{const h=z(E.h),Z=1+.15*h,tx=4*h+500*(1-Z),ty=450*(1-Z),g=el.querySelector('.chg');if(!g)return;
  g.setAttribute('transform',`translate(${tx.toFixed(2)} ${ty.toFixed(2)}) scale(${Z.toFixed(4)}) translate(496 -2) scale(.2533)`);
  const d={};g.querySelectorAll('path[data-p]').forEach(x=>{const k=x.dataset.p;x.setAttribute('d',d[k]=d[k]||bent(k,q))});
  /* click her and she hypnotises you: a spiral turns in each eye */
  {const s=g.querySelector('.cspi'),u=(performance.now()-(E.hy||-9e9))/1900,on=u<1;if(s&&(on||s._on)){s._on=on;s.style.display=on?'':'none';if(on){const k=Math.min(1,u*9,(1-u)*7);[...s.children].forEach((c,n)=>{const e=UEYE[n],p=bend(e[0],e[1],{...q,blink:0},0,1);c.setAttribute('transform',`translate(${p[0].toFixed(1)} ${p[1].toFixed(1)}) scale(${(k*1.22).toFixed(3)})`);c.lastChild.setAttribute('transform',`rotate(${((n?1:-1)*u*1080).toFixed(1)})`)})}}}
  const tz=1+.12*h,tb=el.querySelector('.utb');if(tb)tb.style.transform=`scale(${tz.toFixed(4)})`;
  /* where her fingers are, and how they are turned */
  const A=bend(250,900,q,1),B=bend(235,1120,q,1),da=Math.atan2(A[0]-B[0],B[1]-A[1])-Math.atan2(15,220),ox=-53,oy=-316,gx=A[0]+ox*Math.cos(da)-oy*Math.sin(da),gy=A[1]+ox*Math.sin(da)+oy*Math.cos(da),HX=tx+Z*(496+.2533*gx),HY=ty+Z*(-2+.2533*gy);
  const C=el.querySelectorAll('.ucd'),N=C.length,sp=E.flip<1?z(E.flip):0;
  C.forEach((c,k)=>{const p=E.p[k]||0,e=z(p),sd=E.sd[k]||0,mid=Math.sin(Math.PI*p),out=k!==st.sel,hop=E.flip<1?Math.sin(Math.PI*Math.max(0,Math.min(1,E.flip*1.7-.7*k/N))):0;
   const sx=480+(534+k*(256/Math.max(1,N-1))-480)*tz,sy=450+(424-k*5/N-450)*tz-Math.sin(q.t*1.6+k*1.3)*1.6*h-hop*16*(1-p);
   const x=sx+(HX-sx)*usm(0,.9,p)+mid*(-50+54*sd),y=sy+(HY-sy)*(usm(0,.94,p)*(1-sd)+usm(.1,1,p)*sd)-mid*(6+14*sd),flat=1-usm(0,.7,p),S=.48*tz+(Z-.48*tz)*usm(.05,1,p);
   const ry=180*(1-usm(.06,.98,p))+(p>.5?360*sp+Math.sin(q.t*.9)*5*(1-sp):0);
   c.style.transform=`translate(${(x-70).toFixed(2)}px,${(y-106).toFixed(2)}px) perspective(900px) rotateX(${(flat*73).toFixed(1)}deg) rotateZ(${((-7+da*57.3)*e+flat*(k-(N-1)/2)*2).toFixed(2)}deg) rotateY(${ry.toFixed(1)}deg) scale(${(S/1.15).toFixed(4)})`;c.classList.toggle('mv',p>0&&p<1||E.flip<1);c.style.zIndex=p>.02?(out?3:4):1;c.classList.toggle('held',p>.9&&!out)})};
 /* the shop drifts only while you are in it. One shared clock instead of four layers: same movement, far less work at full screen */
 const drift=dt=>{if(calm)return;const D=E.D&&E.D[0]&&E.D[0].isConnected?E.D:E.D=['usf','usm2','usn','usg'].map(c=>el.querySelector('.'+c));if(!D[0]||(E.dr&&!E.H))return;E.dr=(E.dr||0)+(E.H?dt:.0001);const e=(1-Math.cos(E.dr*Math.PI/9))/2;[5,12,26].forEach((u,i)=>D[i]&&D[i].setAttribute('transform',`translate(${(-u*e).toFixed(2)} ${(u*.25*e).toFixed(2)})`));D[3]&&D[3].setAttribute('transform',`rotate(${(-1.3+1.45*(1-Math.cos(E.dr*Math.PI/2.6))).toFixed(2)})`)};
 const wheel=dt=>{drift(dt);const w=el.querySelector('.chw');if(!w)return;E.wv+=((E.H?420:16)-E.wv)*Math.min(1,dt*(E.H?5:1.6));if(E.h>.98)return;/* the graphics chip turns the wheel, so it is as smooth as the screen allows. Only its speed is set from here */if(E.w!==w){E.w=w;E.wan=w.animate([{transform:'rotate(0deg)'},{transform:'rotate(360deg)'}],{duration:22500,iterations:Infinity});E.wr=1}const wr=E.wv/16;if(Math.abs(wr-E.wr)>E.wr*.04){E.wr=wr;E.wan.playbackRate=wr}const L=Math.floor(q.t*(E.wv>60?22:5))%12;if(L!==E.lit){E.lit=L;w.querySelectorAll('.cws').forEach((x,k)=>{const n=(L-k+12)%12;x.setAttribute('class','cws'+(n%4===0?' lit':n%4===1?' dim':''))})}};
 const step=dt=>{q.t+=dt;const t=q.t,go=(v,to,s)=>v+Math.sign(to-v)*Math.min(Math.abs(to-v),dt/s);
  E.h=go(E.h,E.H,.55);pose();let moving=0;/* each card has momentum: change your mind half way and it curves back instead of jumping */
  E.p=E.p.map((p,k)=>{const to=k===st.sel?1:0,w=5.6;let n=p,v=E.pv[k]||0;for(let j=0;j<4;j++){v+=(w*w*(to-n)-2*w*v)*dt/4;n+=v*dt/4}if(Math.abs(to-n)<.0008&&Math.abs(v)<.02){n=to;v=0}n=Math.max(0,Math.min(1,n));E.pv[k]=v;E.sd[k]+=(to-E.sd[k])*(1-Math.exp(-dt*8));if(n>0&&n<1)moving=Math.max(moving,Math.sin(Math.PI*n));return n});
  if(E.flip<1){const f=E.flip;E.flip=Math.min(1,f+dt/.95);if(f<.5&&E.flip>=.5){st.cg=st.g;re();pose()}}
  const k=1-Math.exp(-dt*7),k2=1-Math.exp(-dt*11);E.lx+=((E.H?E.Lx:Math.sin(t*.43)*.35)-E.lx)*k;E.ly+=((E.H?E.Ly+moving*.7:Math.sin(t*.31)*.2)-E.ly)*k;E.dip+=(moving-E.dip)*k2;
  const am=1+.5*E.h,th=(Math.sin(t*.8)*.02+Math.sin(t*.37)*.012)*am+E.lx*.035+E.dip*.02,tv=(th-E.th)/Math.max(dt,.001);E.th=th;
  /* hair on a spring: it is left behind when the head turns, and the panel sweeping past blows it */
  E.sv+=(-E.sw*46-E.sv*5-tv*1500)*dt;E.sw=Math.max(-46,Math.min(46,E.sw+E.sv*dt));
  E.nb-=dt;if(E.nb<0){E.bl=0;E.nb=1.8+Math.random()*3.6}if(E.bl<1)E.bl=Math.min(1,E.bl+dt/.2);
  Object.assign(q,{br:Math.sin(t*1.9)*am,th,lx:E.lx,ly:E.ly,sw:E.sw,lean:(Math.sin(t*.55)*.0065+E.lx*.004)*am,arm:Math.sin(t*1.1+1)*.018*am,dip:E.dip,blink:E.bl<1?Math.pow(Math.sin(Math.PI*E.bl),.6):0})};
 const scene=()=>{[['.usf',4],['.usl',12],['.usn',26]].forEach(([c,n])=>el.querySelectorAll(c).forEach(x=>x.style.translate=`${(-E.lx*n*E.h).toFixed(1)}px ${(-E.ly*n*.4*E.h).toFixed(1)}px`))};
 const frame=now=>{if(!el.isConnected)return;requestAnimationFrame(frame);if(el._zz){last=now;return}const dt=Math.max(0,Math.min(.05,(now-last)/1000));last=now;step(dt);draw();wheel(dt);if(E.h>0)scene()};
 st.still=()=>{pose();E.p=E.p.map((_,k)=>k===st.sel?1:0);draw()};st.calm=calm;st.gust=v=>{E.sv+=v};st.look=(x,y)=>{E.Lx=x;E.Ly=y};
 st.live=()=>{if(st.run)return;st.run=1;if(calm)st.still();else{pose();draw();requestAnimationFrame(frame)}}};
/* small four-point stars that rise around her while you are here */
const USP=Array.from({length:12},(_,k)=>{const x=[470,860,905,590,945,820,500,880,760,960,835,560][k],s=[13,18,11,9,15,10,8,12,8,9,14,10][k];return`<i class="usk" style="--n:${k};left:${x}px;top:${[395,360,300,380,330,250,300,190,350,250,130,240][k]}px;width:${s*2}px;height:${s*2}px"></i>`}).join('');
W.units={W:1000,H:450,seed:23,bg:'i',v2:1,flat:1,o:{list:''},f:[['list','Units','textarea']],ph:{list:'SEM 1\nENG1005 | Engineering Mathematics / Eng Maths | Notion link | Moodle link'},back:()=>'',
 art:()=>'<rect x="-2400" y="-2000" width="5800" height="5000" class="us1"/>',
 tick(put,o,el,st){let G=parseN(o.list||'');if(!G.length)G=parseN(UNIT0);const P=phase(today()).s||SEMS[SEMS.length-1],sn=+(P.name.match(/\d/)||[1])[0];
  /* this semester, or the next one in a break */
  if(st.g==null){const a=G.findIndex(g=>g.s===sn);st.g=a<0?0:a}st.g=Math.min(st.g,G.length-1);const L=G[st.g].u,N=L.length,k0=G.slice(0,st.g).reduce((a,g)=>a+g.u.length,0);st.L=L;/* red theme: the highlight colour is the page colour, so the row goes red instead */const cv=getComputedStyle(el),v=n=>cv.getPropertyValue(n).trim().toLowerCase(),dl=v('--YH')==='#050505';el.style.setProperty('--ush',dl?'var(--i)':'var(--YH)');el.style.setProperty('--ust',dl?'#fff':'var(--YT)');st.sel=Math.max(0,Math.min(st.sel||0,N-1));
  const at=u=>u.u?`href="${esc(u.u)}" target="_blank" rel="noopener"`:'href="#" data-add="1"';
  /* Moodle's front page until you paste the unit's own address */
  const more=u=>`<a class="ulk" href="${esc(u.m||'https://learning.monash.edu/')}" target="_blank" rel="noopener" aria-label="${esc(u.c)} Moodle">MOODLE</a>`,sv=(c,h)=>`<svg class="chs ${c}" viewBox="0 0 1000 450">${h}</svg>`;
  put('s1',sv('usf',USC[0]));put('s2',sv('usm2 usl',USC[1]));put('cr','<div class="usm2 usl ucar"><i></i></div>');put('sg',sv('usm2 usl usg',USC[3]));put('s3',sv('usn',USC[2]));
  /* the panel that covers the street at rest: a white sheet behind, her wheel in front */
  put('pw','<div class="upw"><i></i></div>');
  put('pn',`<div class="upn"><i></i><svg class="chw" viewBox="-260 -260 520 520">${CHW}</svg></div>`);
  put('sk',USP);
  put('ch',sv('ugo','<g class="chg">'+[['cho','body'],['cho','arm'],['chk','body'],['chd','dress'],['chh','hair'],['chf','skin'],['chi','iris'],['chk','arm'],['chf','hand']].map(([c,k])=>`<path class="${c}" data-p="${k}"/>`).join('')+'<g class="cspi" style="display:none">'+UEYE.map(([,,rx,ry])=>`<g><ellipse rx="${rx*.74}" ry="${ry*.7}"/><g class="csp1"><path d="${Array.from({length:46},(_,n)=>{const a=n*.36,R=2+n*1.02;return(n?'L':'M')+(Math.cos(a)*R).toFixed(1)+' '+(Math.sin(a)*R).toFixed(1)}).join('')}"/></g></g>`).join('')+'</g></g>'));
  put('tb',sv('utb','<polygon points="462,410 858,402 866,1500 442,1500" fill="var(--rk)"/><polygon points="458,406 862,398 863,406 458,414" fill="#fff"/>'));
  /* one real card per unit. The held one is in her hand and the rest lie face down on the table. They change semester half way through the spin */
  st.cg=st.cg==null||!G[st.cg]?st.g:st.cg;const c0=G.slice(0,st.cg).reduce((a,g)=>a+g.u.length,0);
  put('cd',G[st.cg].u.map((u,k)=>`<a class="ucd" data-k="${k}" ${at(u)} tabindex="-1" aria-hidden="true">${tarot(u,c0+k)}</a>`).join(''));st.live();if(st.calm)st.still();
  put('n',`<div class="hd" style="left:24px;top:14px">${word('UNITS',76,300,4,0,-3)}</div>`);
  const rh=Math.min(78,316/N);
  put('ls',L.map((u,k)=>`<div class="urow" data-k="${k}" style="--n:${k};left:${20+k*4}px;top:${(120+k*rh).toFixed(0)}px;height:${(rh-12).toFixed(0)}px"><a class="uo" ${at(u)} aria-label="Open ${esc(u.c)} ${esc(u.n)}"><i>${ROM[k0+k]}</i><em><b style="font-size:${Math.min(27,rh*.4,206/(.68*Math.max(6,u.q.length))).toFixed(1)}px">${esc(u.q)}</b><span style="font-size:${Math.min(17,rh*.25).toFixed(1)}px">${esc(u.c)}</span></em><img class="ufc" alt="" src="${UFACE[(k0+k)%UFACE.length][1]}"></a>${more(u)}</div>`).join(''));
  el.querySelectorAll('.urow').forEach((r,k)=>r.classList.toggle('sel',k===st.sel));
  el.querySelectorAll('.usm').forEach((b,k)=>{b.style.display=G.length>1&&G[k]?'':'none';if(G[k]){b.textContent='SEM '+(G[k].s||k+1);b.setAttribute('aria-pressed',k===st.g)}});
  if(st.vw!==undefined&&st.vw!==st.g)wave(el,'.urow',40);st.vw=st.g;return 6e5},
 on(el,o,st,re,ui){ui([0,1].map(k=>`<button class="mini usm" data-g="${k}" style="left:${326+k*78}px;top:${38-k*3}px">SEM ${k+1}</button>`).join(''));
  chiLive(el,st,re);
  const pick=k=>{if(k===st.sel||!st.L[k])return;st.sel=k;re()};
  el.addEventListener('click',e=>{if(e.target.closest('.chg')){st.E.hy=performance.now();st.gust(420);if(st.calm){st.still();setTimeout(()=>st.still(),1950)}}});
  const at=e=>{const r=e.target.closest('.urow');if(r)pick(+r.dataset.k)};el.addEventListener('mouseover',at);el.addEventListener('focusin',at);
  el.addEventListener('mouseenter',()=>{st.E.H=1;st.gust(330);if(st.calm){st.E.h=1;st.still()}});el.addEventListener('mouseleave',()=>{st.E.H=0;st.gust(-240);if(st.calm){st.E.h=0;st.still()}});
  el.addEventListener('mousemove',e=>{const r=el.getBoundingClientRect(),c=v=>Math.max(-1,Math.min(1,v));st.look(c(((e.clientX-r.left)/r.width-.69)/.42),c(((e.clientY-r.top)/r.height-.34)/.5))});
  /* leaving puts the first unit back, so it always rests the same way */
  el.addEventListener('mouseleave',()=>{if(!el.contains(document.activeElement))pick(0)});
  el.addEventListener('click',e=>{const a=e.target.closest('[data-add]');if(a){e.preventDefault();el.closest('.s').querySelector('.cog')?.click();return}const b=e.target.closest('.usm');if(b&&+b.dataset.g!==st.g){st.g=+b.dataset.g;if(st.calm)st.cg=st.g;else{st.E.flip=0;st.E.bl=0}re()}});
  keys(el,e=>{if(/^[qe]$/i.test(e.key))pick((st.sel+(/e/i.test(e.key)?1:-1)+st.L.length)%st.L.length)})}};
