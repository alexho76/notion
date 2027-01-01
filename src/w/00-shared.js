/* ===== shared helpers for every widget after the calendar ===== */
/* how much of the drawing is really visible (in art units) */
/* empty places in a scene where another version of the widgets can hang something (branch life). They draw nothing here */
const LZ=k=>`<g class="lz lz${k}"/>`,DRESS={room:(k,h)=>h,on(){},dye(){}};
let VX=[-900,2600,-600,1500];function view2(w,h,D){w=w||880;h=h||600;const k=D.vw?Math.min(w/D.vw,h/D.vh):Math.min(w/D.W,h/D.H)*(D.head?.9:.95),x=(w/k-D.W)/2,y=(h/k-D.H)/2;VX=[-x-30,D.W+x+30,-y-30,D.H+y+30]}
const FLAT='<rect x="-2000" y="-2000" width="5000" height="5000" fill="var(--i)"/>';
/* ransom word that fits a width: ab() already shrinks to data-m */
const word=(t,px,m,s=0,cur=0,r=-3)=>`<div class="ab ls" data-m="${m}" data-r="${r}" style="position:relative;height:${Math.round(px*1.22)}px;transform-origin:0 50%">${letters(t,autoRec(t,s),px,s+3,cur)}</div>`;
/* break a name into at most two balanced lines */
const two=(t,n=9)=>{if(t.length<=n||!t.trim().includes(' '))return[t];const w=t.split(/\s+/);let b=1,d=1e9;for(let k=1;k<w.length;k++){const z=Math.max(w.slice(0,k).join(' ').length,w.slice(k).join(' ').length);if(z<d){d=z;b=k}}return[w.slice(0,b).join(' '),w.slice(b).join(' ')]};
/* Big reload rule: everything that changed bounces in as one fast wave, about 0.3s in total */
const wave=(el,sel,dy=22,sc=1.18)=>{const L=[...el.querySelectorAll(sel)],n=Math.max(1,L.length);L.forEach((x,k)=>x.animate([{translate:'0 -'+dy+'px',scale:''+sc,opacity:0},{opacity:1,offset:.4},{translate:'0 0',scale:'1'}],{duration:160,delay:Math.min(16,140/n)*k,easing:'cubic-bezier(.2,1.7,.4,1)',fill:'backwards'}))};
/* option picker row (same component as Appearance) for any list of options */
const RGA=t=>{const px=Math.min(38,Math.round(290/Math.max(4,t.length)));return[...t].map((c,i)=>{const r=[-6,4,-3,6,-5][i%5],y=[0,-2,2,-2,1][i%5],z=i%3===2?.92:[1.06,1,1.1,1,1.04][i%5];return c===' '?'<i style="display:inline-block;width:.24em"></i>':`<i style="display:inline-block;font-style:normal;font-size:${px}px;transform:translateY(${y}px) rotate(${r}deg) scale(${z});margin:0 .5px">${esc(c.toUpperCase())}</i>`}).join('')};
const optRow=(k,l)=>`<div class="f opt"><span class="fl">${l}</span><div class="pk pko" data-k="${k}"><button class="pa" data-s="-1" aria-label="Previous option"></button><b class="pv"></b><button class="pa" data-s="1" aria-label="Next option"></button></div></div>`;
/* stop the nested zooms for people who ask for less motion */
const calm=s=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)s.querySelectorAll('svg').forEach(x=>x.pauseAnimations&&x.pauseAnimations())};
function wireV2(s,D,o,re,remount){
 calm(s);poke(s);
 /* nothing keeps focus after a mouse click; keyboard users keep theirs */
 s.addEventListener('click',e=>{const b=e.detail&&e.target.closest('.mini,.mi,.wk');if(b)b.blur()});
 /* rebuild when the box grows past what was drawn, or gets much smaller */
 {const V0=VX.slice();let tm,w0=s.clientWidth,h0=s.clientHeight;const ro=new ResizeObserver(()=>{clearTimeout(tm);tm=setTimeout(()=>{if(!s.isConnected){ro.disconnect();return}const w=s.clientWidth,h=s.clientHeight;if(!w||!h||(w===w0&&h===h0))return;if(!s.querySelector('.set').hidden){w0=h0=0;return}view2(w,h,D);const g=VX[0]<V0[0]-20||VX[1]>V0[1]+20||VX[2]<V0[2]-20||VX[3]>V0[3]+20||(V0[1]-V0[0])>(VX[1]-VX[0])*1.5;w0=w;h0=h;if(g){ro.disconnect();remount()}},250)});ro.observe(s)}
 s.querySelectorAll('.pko').forEach(p=>{const k=p.dataset.k,O=(D.f.find(f=>f[0]===k)||[])[2],K=Object.keys(O),pv=p.querySelector('.pv'),[a,b]=p.querySelectorAll('.pa');
  const draw=()=>{const i=Math.max(0,K.indexOf(o[k]));pv.innerHTML=RGA(O[K[i]]);a.classList.toggle('end',i===0);b.classList.toggle('end',i===K.length-1)};draw();
  p.onclick=e=>{const r=p.getBoundingClientRect(),i=Math.max(0,K.indexOf(o[k]))+(e.clientX<r.left+r.width/2?-1:1);if(i<0||i>=K.length)return;o[k]=K[i];draw();pv.classList.remove('flip');void pv.offsetWidth;pv.classList.add('flip');if(k==='face'){s._dirty=1;s._remount=()=>remount(k);re()}else re()}});
 /* the panel shrinks to fit small embeds, goes two-column on wide strips, and scrolls (slanted bar) as a last resort */
 const set=s.querySelector('.set'),lst=set.querySelector('.lst'),bar=document.createElement('div');bar.className='psb';bar.hidden=true;bar.innerHTML='<i></i>';set.append(bar);
 if(!D.head)set.querySelector('.shat')?.insertAdjacentHTML('afterend',`<svg class="sfut" viewBox="0 0 1010 1064" aria-hidden="true">${futa('f1',0,0,1,16,DOTS1)}</svg>`);
 const th=bar.firstChild,sync=()=>{const v=lst.clientHeight/lst.scrollHeight;th.style.height=v*100+'%';th.style.top=lst.scrollTop/lst.scrollHeight*100+'%'};lst.addEventListener('scroll',sync);
 const drag=e=>{const r=bar.getBoundingClientRect();lst.scrollTop=(e.clientY-r.top)/r.height*lst.scrollHeight-lst.clientHeight/2};bar.onpointerdown=e=>{bar.setPointerCapture(e.pointerId);drag(e);bar.onpointermove=drag};bar.onpointerup=()=>{bar.onpointermove=null};
 s.fitSet=()=>{s.style.setProperty('--cs',Math.max(.58,Math.min(1.5,Math.min(s.clientWidth/620,s.clientHeight/300))).toFixed(2));if(set.hidden)return;const w=set.clientWidth,h=set.clientHeight;set.classList.toggle('wide',w/h>1.95&&h<760);set.classList.toggle('slim',h<125);set.classList.toggle('roomy',w>=560&&h>=380&&w/h<=1.95);lst.classList.remove('sc2');lst.style.maxHeight='';bar.hidden=true;
  const kids=[...set.children].filter(x=>!x.matches('.shat,.psb,.sfut,.msg:empty,.md')),box=()=>{let t=1e9,b=-1e9,l=1e9,r=-1e9;kids.forEach(x=>{const q=x.getBoundingClientRect();if(!q.height)return;t=Math.min(t,q.top);b=Math.max(b,q.bottom);l=Math.min(l,q.left);r=Math.max(r,q.right)});const k=set.getBoundingClientRect();return[(b-t),l-k.left]};
  const H=h*(set.classList.contains('wide')?.74:.78),big=Math.max(1,Math.min(2.1,h/620)),lo=set.classList.contains('wide')?.3:.52;let z=big;for(;z>lo;z-=.04){set.style.setProperty('--sz',z.toFixed(2));const[a,l]=box();if(a<=H&&l>=w*.06)break}
  set.classList.toggle('tiny',z<.75);const[a]=box();if(a>H){lst.classList.add('sc2');const rest=a-lst.getBoundingClientRect().height;lst.style.maxHeight=Math.max(60,(H-rest)/z)+'px';const q=lst.getBoundingClientRect(),k=set.getBoundingClientRect();bar.hidden=false;bar.style.left=q.right-k.left-16+'px';bar.style.top=q.top-k.top+4+'px';bar.style.height=q.height-8+'px';sync()}};
 s.fitSet();
}
/* word with a two-colour sticker outline. Two flat copies sit behind it (stacked drop-shadow filters did the same at 6 fps) */
const ringed=(h,c,e)=>'<span class="ob" aria-hidden="true">'+h.replace(/<span class="l" style="([^"]*)"/g,(m,s)=>{s=s.replace(/;color:var\([^)]*\)/,'');
 if(s.includes('polygon('))s=s.replace(/background:var\([^)]*\)/,`background:${c};box-shadow:0 0 0 ${e+2}px ${c};color:transparent`).replace(/polygon\(([^)]*)\)/,(m,p)=>'polygon('+p.split(',').map(q=>q.split(' ').map(v=>`calc(${v} ${parseFloat(v)<50?'-':'+'} ${e}px)`).join(' ')).join(',')+')');
 else s+=`;color:${c};text-shadow:`+Array.from({length:12},(_,k)=>`${(e*Math.cos(k*Math.PI/6)).toFixed(1)}px ${(e*Math.sin(k*Math.PI/6)).toFixed(1)}px 0 ${c}`).join(',');
 return`<span class="l" style="${s}"`})+'</span>';
const sticker=(t,px,m,s=0,cur=0,r=-3)=>{const h=letters(t,autoRec(t,s),px,s+3,cur);return`<div class="ab ls" data-m="${m}" data-r="${r}" style="position:relative;height:${Math.round(px*1.22)}px;transform-origin:0 50%">${ringed(h,'var(--w)',5)}${ringed(h,'var(--k)',3)}<span class="ob on">${h}</span></div>`};
/* gallery only: two copies of one widget on a page must not share clip shapes */
let uq=0;const uniq=s=>{const M={};s.querySelectorAll('svg [id]').forEach(e=>{const n=e.id+'_'+uq;M[e.id]=n;e.id=n});uq++;s.querySelectorAll('svg *').forEach(e=>{for(const a of[...e.attributes])if(a.value.includes('#'))e.setAttribute(a.name,a.value.replace(/url\(#([^)]+)\)/g,(m,k)=>M[k]?`url(#${M[k]})`:m).replace(/^#(.+)$/,(m,k)=>a.name.endsWith('href')&&M[k]?'#'+M[k]:m))})};
/* nothing is ever a still picture. alive(el, fn) calls fn(seconds, hover 0 to 1, step) for as long as the widget is on the page: on every frame the screen can show. Not used with reduced motion */
/* a widget sleeps when nobody can see it: the browser tab is in the background, the window is minimised or covered, or the widget is scrolled out of view.
   Asleep means no drawing, no movement and no timers. It wakes at once, with the right time on it */
const NAP=(()=>{const A=new Set(),nap=s=>{const z=document.hidden||!!s._off;if(!!s._zz===z)return;s._zz=z;s.classList.toggle('zzz',z);if(!z&&s._wake)s._wake()},io=window.IntersectionObserver&&new IntersectionObserver(E=>E.forEach(e=>{e.target._off=!e.isIntersecting;nap(e.target)}));
 document.addEventListener('visibilitychange',()=>A.forEach(s=>s.isConnected?nap(s):A.delete(s)));return s=>{A.add(s);io&&io.observe(s)}})();
const alive=(el,fn)=>{const Z=el.closest('.s')||el;if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;let H=0,h=0,t=0,last=performance.now();el.addEventListener('mouseenter',()=>H=1);el.addEventListener('mouseleave',()=>H=0);
 const f=now=>{if(!el.isConnected)return;requestAnimationFrame(f);if(Z._zz){last=now;return}const d=Math.max(0,Math.min(.05,(now-last)/1000));last=now;t+=d;h=H?Math.min(1,h+d/.4):Math.max(0,h-d/.4);fn(t,h*h*(3-2*h),d,H)};requestAnimationFrame(f)};
/* small things in a scene that answer. pk(kind, drawing, origin): it swells a little under the pointer and does its trick on a click.
   kinds: hop, spin, shake, swing (hangs from the top), squash. t:1 also switches it between two looks (class on). burst() throws a few stars out of it */
const pk=(kind,h,o={})=>`<g class="egg p-${kind}${o.c?' '+o.c:''}"${o.t?' data-t="1"':''}${o.n?` aria-label="${o.n}"`:''}${o.d?` data-do="${o.d}"`:''}${o.k!=null?` data-k="${o.k}"`:''}><g class="egi"${o.o?` style="transform-box:view-box;transform-origin:${o.o}"`:''}>${h}</g>${o.x||''}</g>`;
const burst=(x,y,r=34,n=7,z=5)=>`<g transform="translate(${x} ${y})" pointer-events="none">${Array.from({length:n},(_,i)=>`<g class="brp" style="--a:${Math.round(i*360/n+11)}deg;--r:${-Math.round(r*(i%2?.7:1))}px"><polygon points="${star(0,0,i%3===2?4:5,z*(i%2?.8:1.15),z*.45)}" fill="${['var(--ch)','#fff','var(--oy,#ffd45e)'][i%3]}"/></g>`).join('')}</g>`;
/* a piece that moves on hover keeps feeling the mouse where it was before it moved: an unseen copy of its old outline stays behind while you are on it. Without it the piece slips off a still mouse, falls back and starts again */
const hold=s=>{let G=null,C=null;const NS='http://www.w3.org/2000/svg',drop=()=>{C&&C.remove();C=G=null};
 s.addEventListener('pointerover',e=>{const g=e.target.closest&&e.target.closest('.egg,.ctn,.cd,.cb.nmd');if(g===G)return;drop();if(!g)return;if(g.matches('.cd')){G=g;C=document.createElement('i');C.className='egc';C.setAttribute('aria-hidden','true');g.appendChild(C);return}const m=g.querySelector(':scope>.egi,:scope>.ctz,:scope>.cbt'),P=m&&g.getScreenCTM&&g.getScreenCTM();if(!P)return;G=g;C=document.createElementNS(NS,'g');C.setAttribute('class','egc');const I=P.inverse();
  for(const q of m.matches('.cbt')?[m]:m.querySelectorAll('path,rect,circle,ellipse,polygon,polyline,line,image,text')){const y=getComputedStyle(q),M=q.getScreenCTM();if(!M||y.pointerEvents==='none'||y.visibility==='hidden')continue;let c;if(/^(image|text)$/.test(q.tagName)){let b;try{b=q.getBBox()}catch(_){continue}c=document.createElementNS(NS,'rect');for(const k of['x','y','width','height'])c.setAttribute(k,b[k]);c.setAttribute('fill','transparent')}else{c=q.cloneNode(false);for(const k of['class','style','id','opacity','filter','mask'])c.removeAttribute(k);if(y.fill==='none'&&y.stroke==='none')continue;c.setAttribute('fill',y.fill==='none'?'none':'transparent');c.setAttribute('stroke',y.stroke==='none'?'none':'transparent');c.setAttribute('stroke-width',y.strokeWidth)}
   const T=I.multiply(M);c.setAttribute('transform',`matrix(${[T.a,T.b,T.c,T.d,T.e,T.f].map(v=>v.toFixed(4)).join(' ')})`);C.appendChild(c)}
  g.insertBefore(C,g.firstChild)});s.addEventListener('pointerleave',drop)};
const poke=s=>{hold(s);s.addEventListener('click',e=>{const g=e.target.closest&&e.target.closest('.egg');if(!g)return;if(g.dataset.t)g.classList.toggle('on');g.classList.remove('hit');void g.getBoundingClientRect();g.classList.add('hit');clearTimeout(g._ht);g._ht=setTimeout(()=>g.classList.remove('hit'),1300)})};
/* a blink every few seconds: 0 open, 1 shut */
const blinker=()=>{let w=1.5,b=1;return d=>{w-=d;if(w<0){b=0;w=1.8+Math.random()*3.4}if(b<1)b=Math.min(1,b+d/.2);return b<1?Math.sin(Math.PI*b):0}};
