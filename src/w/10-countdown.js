/* COUNTDOWN: the deadline banner from the corner of the screen in the game. One colour and black: "Days until", the event, the number on tilted cards, a strip underneath.
   Joker sprints behind it in silhouette, from the victory screen. Hover: he runs, the floor streaks past. NEXT: the cards deal again. Click the number for weekdays or hours */
const JKF=JOKRUN.map((d,k)=>`<path class="jf" style="--n:${k}" d="${d}"/>`).join('');
/* the city. Three layers slide right as he runs left, each one a strip that repeats exactly, so the loop has no seam.
   Every 160 of rooftop is one stride and the gaps between buildings pass under him while both feet are off the ground */
const CITY=(()=>{let q=7;const r=()=>(q=(q*16807)%2147483647)/2147483647,B=(x,y,w,h)=>`M${x} ${y}h${w}v${h}h${-w}z`,R=168;
 const rep=(w,cls,h)=>`<g class="${cls}">${[-2,-1,0,1].map(k=>`<g transform="translate(${k*w} 0)">${h}</g>`).join('')}</g>`;
 const win=(x,y,w,h,dx,dy,ww,wh,p)=>{let d='';for(let a=x;a+ww<=x+w;a+=dx)for(let b=y;b+wh<=y+h;b+=dy)if(r()<p)d+=B(a,b,ww,wh);return d};
 /* far: hazy blocks and a lattice tower */
 let f='',fw='';for(let x=0;x<1280;){const w=34+Math.floor(r()*5)*9,h=26+r()*58;f+=B(x,R-h,w+1,200);if(r()<.35)f+=`M${x+w/2-1.5} ${R-h}l1.5 -${(12+r()*14).toFixed(0)}l1.5 40z`;fw+=win(x+6,R-h+8,w-10,h-10,9,11,4,5,.3);x+=w}
 f+=[330,970].map(x=>`M${x-24} ${R}L${x-5} ${R-92}L${x-1.5} ${R-146}h3L${x+5} ${R-92}L${x+24} ${R}h-9L${x} ${R-52}L${x-15} ${R}z`+B(x-11,R-78,22,5)+B(x-7,R-104,14,4)).join('');
 /* middle: skyscrapers with stepped, slanted and flat tops */
 let m='',mw='';for(let x=0,k=0;x<1280;k++){const w=Math.min(1280-x,58+Math.floor(r()*4)*14),h=[56,90,40,74,104,50,68][k%7],g=w>40?14+r()*22:0,t=k%4,a=R-h;
  m+=t===0?`M${x} ${a+16}L${x+w} ${a}V400H${x}z`:t===1?B(x,a,w,300)+B(x+w*.2,a-11,w*.6,12)+B(x+w*.38,a-22,w*.24,12):t===2?B(x,a,w,300)+B(x+w*.7,a-30,2.5,31)+B(x+w*.55,a-14,2,15):`M${x} 400V${a}H${x+w*.62}V${a+20}H${x+w}V400z`;
  mw+=win(x+8,a+24,w-14,h-20,11,13,6,7,.42);x+=w+g}
 /* near: the roofs he runs on, with tanks, vents, huts and masts standing on them */
 let b='',e='',w='',o='';[[0,160],[160,320],[480,160],[640,160],[800,320],[1120,160]].forEach(([x,n],k)=>{const l=x+13,z=n-26;b+=B(l,R,z,240)+B(l-4,R,z+8,7);e+=B(l-4,R-2.5,z+8,3.5);w+=win(l+10,R+18,z-16,110,17,19,10,11,.5);
  const tank=u=>`M${u} ${R}v-14h3v14zM${u+23} ${R}v-14h3v14z`+B(u-3,R-38,32,25)+`M${u-6} ${R-37}L${u+13} ${R-50}L${u+32} ${R-37}z`,hut=u=>B(u,R-26,38,26)+B(u-3,R-30,44,5)+B(u+26,R-44,2.5,16),ac=u=>B(u,R-13,20,11)+B(u+24,R-13,20,11)+B(u,R-3,44,3),mast=u=>`M${u} ${R}L${u+7} ${R-66}L${u+14} ${R}h-3L${u+7} ${R-44}L${u+3} ${R}z`+B(u-2,R-50,18,2.5)+B(u+1,R-58,12,2.5),rail=(u,n)=>B(u,R-15,n,2)+B(u,R-8,n,1.5)+Array.from({length:Math.floor(n/12)+1},(_,i)=>B(u+i*12,R-15,1.8,15)).join('');
  o+=[tank(l+20)+rail(l+62,60),hut(l+18)+ac(l+76)+mast(l+150)+tank(l+214),ac(l+14)+mast(l+88),rail(l+8,48)+hut(l+74),tank(l+30)+rail(l+80,72)+hut(l+176)+ac(l+236),mast(l+24)+ac(l+66)][k]});
 /* a few windows that go on and off, and warning lights on the masts */
 const mr=[...mw.matchAll(/M([\d.]+) ([\d.]+)/g)].filter((_,k)=>k%3===1),tw=Array.from({length:12},(_,g)=>`<path class="ctk" style="--n:${g*1.31}" d="${mr.filter((_,k)=>(k*7)%12===g).map(q=>B(+q[1],+q[2],6,7)).join('')}"/>`).join('')+Array.from({length:6},(_,g)=>`<path class="ctoff" style="--n:${g*1.7}" d="${[...mw.matchAll(/M([\d.]+) ([\d.]+)/g)].filter((_,k)=>k%3===2&&(k*5)%6===g).map(q=>B(+q[1],+q[2],6,7)).join('')}"/>`).join(''),bc=[[336,0],[587,1],[917,2],[1164,3]].map(([x,n])=>`<rect class="ctk bcn" style="--n:${n}" x="${x}" y="${R-70}" width="6" height="6"/>`).join('');
 return rep(1280,'cy cy3',`<path class="ctf" d="${f}"/><path class="ctfw" d="${fw}"/>`)+rep(1280,'cy cy2',`<path class="ctm" d="${m}"/><path class="ctmw" d="${mw}"/>${tw}`)+rep(1280,'cy cy1',`<path class="co" d="${o}"/><path class="ctrf" d="${b}"/><path class="ctw" d="${w}"/><path class="ck" d="${e}"/>${bc}`)})();
/* the whole city from far away, for when nobody is looking. He is a speck on the tallest roof, at 262,132 */
const PANO=(()=>{let q=23;const r=()=>(q=(q*16807)%2147483647)/2147483647,row=(y,lo,hi,w0,c,p)=>{let d='',l='',n=0;const K=Array.from({length:7},()=>'');for(let x=-900;x<1400;){const w=w0+r()*w0,h=lo+r()*(hi-lo);if(!(y>150&&x+w>214&&x<310)){d+=`M${x.toFixed(1)} 400V${(y-h).toFixed(1)}h${w.toFixed(1)}V400Z`;for(let a=x+2;a<x+w-2;a+=3.4)for(let b=y-h+4;b<y+60;b+=4.6)if(r()<p&&a+1.6<x+w-1){n++;if(c!=='ctf'&&n%2)K[(n>>1)%7]+=`M${a.toFixed(1)} ${b.toFixed(1)}h1.800v2.200h-1.800Z`;else l+=`M${a.toFixed(1)} ${b.toFixed(1)}h1.500v1.800h-1.500Z`}}x+=w}return`<path class="${c}" d="${d}"/><path class="${c==='ctf'?'ctfw':c==='ctm'?'ctmw':'ck cpw'}" d="${l}"/>`+K.map((d,g)=>d?`<path class="ctk" style="--n:${(g*1.17+y%5).toFixed(2)}" d="${d}"/>`:'').join('')};
 return row(138,6,30,13,'ctf',.16)+row(154,6,34,16,'ctm',.2)+row(182,4,34,20,'ctrf',.1)+'<path class="ctrf" d="M222 400V146H232V139H246V132H284V141H300V400ZM290 141V118H291.500V141Z"/><rect class="ctk bcn ck" style="--n:1" x="289.500" y="116" width="2.500" height="2.500"/>'+Array.from({length:26},(_,k)=>`<rect class="ck cpw" x="${228+k%7*9}" y="${152+Math.floor(k/7)*11}" width="2.500" height="3.500" opacity="${k%3?.25:.9}"/>`).join('')+Array.from({length:9},(_,g)=>`<path class="ctk" style="--n:${g*.83}" d="M${228+(g*5)%7*9} ${152+g%5*11}h2.500v3.500h-2.500ZM${228+(g*3+2)%7*9} ${163+g%4*11}h2.500v3.500h-2.500Z"/>`).join('')})();
Object.assign(W.countdown,{v2:1,flat:1,bg:'i',back:()=>'',ph:{list:'2027-03-01 Semester 1\n2027-03-29 to 2027-04-02 Break'},
 art:()=>`<rect x="-2000" y="-2000" width="5000" height="5000" class="cb0"/>`,
 async tick(put,o,el,st){let L=parseE(o.list);if(!L.length&&o.date)L=parseE(o.date+' '+(o.title||'My event'));if(!L.length)L=parseE(await text('events.txt'));if(!L.length)L=parseE(EVENTS);
  const T0=today(),up=L.filter(e=>(e.e||e.t)>=T0);L=up.length?up:L.slice(-1);st.n=L.length;const i=st.i%L.length,e=L[i],on=e.e&&e.t<=T0&&e.e>=T0,n=on?Math.round((e.e-T0)/DAY)+1:Math.round((e.t-T0)/DAY),a=Math.abs(n),s=String(a),wk=Math.floor(a/7),d=a%7,pl=(q,x)=>q+' '+x+(q===1?'':'s');
  const top=on?pl(2,'Day').replace('2 ','')+' left of':n===0?'Today is':n<0?'Days since':'Days until',
   big=a<7?'':pl(wk,'week')+(d?' '+pl(d,'day'):''),wd=((on?'Ends ':'')+show(on?e.e:e.t,{weekday:'short',day:'numeric',month:'short',...(!on&&a>300?{year:'numeric'}:{})})).replace(',','');
  /* click the number: days, weekdays, hours */
  let U=n>0&&!on?(st.u||0):0,num1=n===0&&!on?'NOW':s,lb=top;if(U){const T=T0+(now().h*36e5+now().m*6e4);if(U===1){let c=0;for(let t=T0;t<e.t;t+=DAY){const w=new Date(t).getUTCDay();if(w&&w<6)c++}num1=String(c);lb='Weekdays until'}else{num1=String(Math.max(0,Math.ceil((e.t-T)/36e5)));lb='Hours until'}}
  put('jk',`<svg class="full cty" viewBox="0 0 440 290"><g class="cdls"><path class="cdl" d="M-9 0L-46 -420H46L9 0Z"/><path class="cdl" d="M-9 0L-38 -420H38L9 0Z"/></g><circle cx="182" cy="78" r="72" class="cmo"/><g class="cpn">${PANO}</g><g class="czm" style="display:none">${CITY}</g><g class="cjk" transform="translate(262 132) scale(.065) translate(-170 -168)"><g class="jkr"><g class="jkb" transform="translate(96 5.5) scale(.1186)">${JKF}</g></g></g></svg>`);
  /* cards: a black copy behind, then the coloured ones edge to edge so they read as one shape. NOW is split over two cards, as FEW is in the game */
  const cs=num1==='NOW'?['NO','W']:[...num1],cw=cs[0]==='NO'?56:[0,68,60,47,38,31][Math.min(5,cs.length)],tw=cw*cs.length+18,cd=q=>cs.map((c,k)=>`<b style="--k:${k}">${q?`<span>${c}</span>`:''}</b>`).join('');
  put('num',`<div class="cnum num cn${cs.length}${cs[0]==='NO'?' nw':''}${n>0&&!on?' pk2':''}" style="--cw:${cw}px"><div class="cbk">${cd(0)}</div><div class="cfr">${cd(1)}</div></div>`);
  put('tp',`<div class="clb it"><b data-t="${lb}">${lb}</b></div>`);
  put('n',`<div class="cev it"><b data-t="${esc(e.n)}:">${esc(e.n)}:</b></div>`);
  put('st',`<div class="cst it"><svg viewBox="0 0 460 60" preserveAspectRatio="none"><polygon points="0,4 452,0 460,58 14,60" fill="#0b0810"/><polygon points="10,10 440,6 444,42 18,46" class="ck"/></svg><b><span>${big?esc(big)+', ':''}${esc(wd)}</span></b></div>`);
  /* long names: squeeze first, then smaller, then two lines */
  const B=el.querySelector('.cev b'),mx=440-24-22-tw,K=.8,L0=.6;B.style.cssText='';let z=49;const fit=()=>Math.min(K,mx/B.offsetWidth);
  for(;z>30&&fit()<L0;z-=2)B.style.fontSize=(z-2)+'px';
  if(fit()<L0){z=22;B.style.cssText='white-space:normal;line-height:1;letter-spacing:0;--ol:7px;--fat:.4px;font-size:22px;width:'+mx/.7+'px';for(;z>17&&B.offsetHeight>z*2.2;z--)B.style.fontSize=(z-1)+'px';if(B.offsetHeight>z*2.2)B.style.cssText+=';display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden'}
  B.style.transform=`scaleX(${fit().toFixed(3)})`;const Q=el.querySelector('.cst span');Q.style.fontSize='';for(let q=23;q>12&&Q.offsetWidth*1.15>384;q--)Q.style.fontSize=(q-1)+'px';
  /* which event this is, out of how many */
  put('dots',L.length>1?`<div class="ccnt"><b data-t="${i+1}/${L.length}">${i+1}/${L.length}</b></div>`:'');
  el.querySelectorAll('.car').forEach(b=>b.style.display=L.length>1?'':'none');
  if(st.rl){st.rl=0;wave(el,'.cnum,.clb,.cev,.cst')}return 6e4},
 on(el,o,st,re,ui){let P=.909;alive(el,(t,h,d,H)=>{const C=el.querySelector('.cty');if(!C)return;
  /* the camera: from the far side of the city, where he is only just there, to right beside him. The far view grows and hands over to the near one on the way */
  st.z=Math.max(0,Math.min(1,(st.z||0)+(H?d/1.25:-d/.9)));const zq=st.z*st.z*(3-2*st.z),zs=.065*(1/.065)**zq,X=(262-92*zq).toFixed(2),Y=(132+36*zq).toFixed(2),pn=C.querySelector('.cpn'),cz=C.querySelector('.czm'),u=Math.max(0,Math.min(1,(zq-.42)/.2));
  if(C._z!==zq){C._z=zq;const m=`translate(${X} ${Y}) scale(${zs.toFixed(4)}) translate(-170 -168)`;C.querySelector('.cjk').setAttribute('transform',m);cz.setAttribute('transform',m);cz.style.display=u>0?'':'none';cz.style.opacity=u;pn.style.display=u<1?'':'none';pn.setAttribute('transform',`translate(${X} ${Y}) scale(${(zs/.065).toFixed(3)}) translate(-262 -132)`)}
  /* he never stops running. P counts strides; one stride is 160 of rooftop, so he always lands on a roof */
  P+=d/.66;const J=C.querySelectorAll('.jf'),k=Math.floor((P%1)*8+1e-6)%8;if(J.length!==8)return;if(C._k!==k){C._k=k;J.forEach((x,i)=>x.style.visibility=i===k?'visible':'hidden')}
  if(u>0)[['.cy1',160],['.cy2',40],['.cy3',160/12]].forEach(([c,v])=>C.querySelector(c).setAttribute('transform',`translate(${((P*v)%1280).toFixed(2)} 0)`));
  C.querySelectorAll('.cdl').forEach((x,i)=>x.setAttribute('transform',`translate(${i?344:58} 176) rotate(${((i?-14:20)+Math.sin(t*(i?.62:.5)+i*2)*30).toFixed(2)})`));
  const N=el.querySelector('.cnum');if(N)N.style.translate=`0 ${(Math.sin(t*1.5)*1.8).toFixed(2)}px`});
  /* the name and strip are sized by measuring, so measure again once the fonts are in */Promise.all(['700 60px "Heros Cn"','700 60px Heros','700 21px Arsenal'].map(f=>document.fonts.load(f))).then(()=>re(),()=>{});const ar=(c,l,x,d)=>`<button class="mini car ${c}" style="left:${x}px;top:13px;width:32px;height:30px" aria-label="${l} event"><svg viewBox="0 0 32 30"><path d="${d}"/></svg></button>`;ui(ar('cdp','Previous',282,'M22 5V25L8 15z')+ar('nx','Next',370,'M10 5V25L24 15z'));const back=()=>{st.i=(st.i-1+(st.n||1))%(st.n||1);st.rl=1;re()};el.querySelector('.cdp').onclick=back;const go=()=>{st.i=(st.i+1)%(st.n||1);st.rl=1;re()};el.querySelector('.nx').onclick=go;el.addEventListener('click',e=>{if(!e.target.closest('.num.pk2'))return;st.u=((st.u||0)+1)%3;st.rl=1;re()});keys(el,e=>{if(/^e$/i.test(e.key))go();if(/^q$/i.test(e.key))back()})}});
