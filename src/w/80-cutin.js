/* CUT-IN: hovering a header plays the Persona 5 cut-in pose by pose, on the game's own timing. Drawn steps, held for 2 to 4 frames each, no easing.
   In:  the closing poses turned round (I5 to I1), so the tear rips open left to right with the same colour tail, then holds in colour.
   Out: !! cracks, O1 O2 O3 O4 the tear closes to the right and leaves a tail of colour, O5 last scrap.
   Data (outlines, picture) is in 79-cutart.js */
const LCG=q=>()=>(q=(q*9301+49297)%233280)/233280;
/* a closing pose turned round: left and right swap, but it stays inside the wedge of the held tear */
const turnPose=(()=>{const c=POSE.A5.c.split(',').map(Number),T=[],B=[];for(let k=0;k<c.length;k+=2)(k&&c[k]<=c[k-2]||B.length?B:T).push([c[k],c[k+1]]);B.reverse();const at=(e,x)=>{x=Math.max(0,Math.min(1280,x));for(let k=1;k<e.length;k++)if(x<=e[k][0])return e[k-1][1]+(e[k][1]-e[k-1][1])*(x-e[k-1][0])/((e[k][0]-e[k-1][0])||1);return e[e.length-1][1]},
 t=q=>{const a=q.split(',').map(Number),o=[];for(let k=0;k<a.length;k+=2){const x=a[k],X=1280-x,m=(at(T,x)+at(B,x))/2,h=at(B,x)-at(T,x),M=(at(T,X)+at(B,X))/2,H=at(B,X)-at(T,X);o.push(X,Math.round(M-(a[k+1]-m)*H/h))}return o.join(',')};
 return P=>({w:P.w.map(t),g:(P.g||[]).map(t),...(P.c?{c:t(P.c)}:{})})})();
for(const k of[1,2,3,4,5])POSE['I'+k]=turnPose(POSE['O'+k]);
const cutin=(V,who)=>{const u='ci'+uid++,wide=V>800,kx=V/1280,nn=v=>+v.toFixed(1),mx=x=>nn(x*kx),my=y=>nn((y-95)*.46+8);
 /* one outline to one path; j shakes the free points so the held edge flickers */
 const pth=(q,j=0,r)=>{const a=q.split(',').map(Number),xs=a.filter((_,k)=>!(k&1)),big=Math.max(...xs)-Math.min(...xs)>150;let d='';for(let k=0;k<a.length;k+=2){let x=mx(a[k]),y=my(a[k+1]);/* long shapes run off both ends of the window */if(big&&a[k]<4){x=-900;y+=34}else if(big&&a[k]>1275){x=V+900;y-=40}if(j&&a[k]>4&&a[k]<1276){x=nn(x+(r()-.5)*j*2.2);y=nn(y+(r()-.5)*j)}d+=(k?' ':'M')+x+' '+y}return d+'Z'},
  all=(l,j,r)=>(l||[]).map(q=>pth(q,j,r)).join(''),
  /* picture: the point between the eyes sits in the middle of the tear */
  F=FACES[who]||FACES.futaba,s=(wide?.74:.51)*F.z,/* his eyes are wide apart: a little to the right, so the title does not touch them */ax=wide?740:who==='morgana'?394:372,ay=wide?133:128,ox=nn(ax-F.c[0]*s),oy=nn(ay-F.c[1]*s),rx=nn(ox+F.w*s),turn=F.r?` transform="rotate(${F.r} ${ax} ${ay})"`:'',
  /* e:2 = the picture stops in the middle of her hair, so the edge is cut into locks with a dark outline. The outline is only there on the right: behind the whole picture it would fill the see-through side too */
  EDGE='Q880 2 940 74T990 196L968 190 982 262 948 254 962 330 926 320 934 430',LOCK=`M-20 -20H740${EDGE}H-20Z`,
  art=c=>(F.e===2?`<clipPath id="${u}k"><path style="visibility:visible" d="${LOCK}"/></clipPath><path d="M740 -20${EDGE}" transform="translate(${ox} ${oy}) scale(${s})" fill="none" stroke="#0b0810" stroke-width="16" stroke-miterlimit="6"/><g transform="translate(${ox} ${oy}) scale(${s})"><image href="${F.src}" width="${F.w}" height="${F.h}" clip-path="url(#${u}k)" class="${c}"/></g>`:`<image href="${F.src}" x="${ox}" y="${oy}" width="${nn(F.w*s)}" height="${nn(F.h*s)}" class="${c}"/>`),
  back=c=>(F.l?`<path d="M${ox+8} -80L${ox-26} -20 ${ox-14} 40 ${ox-44} 96 ${ox-20} 130 ${ox-52} 190 ${ox-22} 330H${ox+8}Z" fill="${c}"/>`:'')+(F.e===1?`<path d="M${rx-3} -90L${rx+70} -90 ${rx+34} -10 ${rx+58} 44 ${rx+22} 84 ${rx+46} 140 ${rx+10} 176 ${rx+30} 330H${rx-3}Z" fill="${c}"/>`:''),
  full=`<g class="cbg">${(CBG[who]||CBG.futaba)(V,ax,ay)}</g><g class="ci-look"><g class="ci-bob" style="transform-origin:${ax}px ${ay}px"><g${turn}>${back('#000')}${art('')}</g></g></g>`,
  pose=(k,t,d,pic,c='')=>{const P=POSE[k],w=all(P.w),g=all(P.g);return`<g class="ci-p ${c}" style="--t:${t}ms;--d:${d}ms">${P.c?`<clipPath id="${u+k+c}"><path d="${pth(P.c)}"/></clipPath>`:''}<path class="ci-k" d="${w+g+(P.c?pth(P.c):'')}"/>${pic?`<g clip-path="url(#${u+k+c})">${pic}</g>`:''}${g?`<path d="${g}" fill="var(--cic)" fill-rule="evenodd"/>`:''}<path d="${w}" fill="#fff" fill-rule="evenodd"/></g>`},
  /* the held pose: same tear, four slightly different edges */
  hold=()=>{const P=POSE.A5,r=LCG(31);return`<g class="ci-p ci-hold" style="--t:250ms;--d:0ms"><clipPath id="${u}h"><path d="${pth(P.c)}"/></clipPath><path class="ci-k" d="${all(P.w)+pth(P.c)}"/><g clip-path="url(#${u}h)">${full}</g>${[0,1,2,3].map(k=>{const d=all(P.w,k?5:0,r);return`<g class="ci-fl ci-f${k}"><path class="ci-k ci-k2" d="${d}"/><path d="${d}" fill="#fff" fill-rule="evenodd"/></g>`}).join('')}</g>`},
  /* !! keeps its real proportions, only the tear is stretched to the header */
  bz=wide?.5:.44,bx=wide?1262:644,bang=(k,t,d,c)=>{const p=POSE[k].w.map(q=>{const a=q.split(',');let o='';for(let n=0;n<a.length;n+=2)o+=(n?' ':'M')+nn(bx+(a[n]-1105)*bz)+' '+nn((a[n+1]-262)*bz+118);return o+'Z'}).join('');return`<g class="ci-p ${c}" style="--t:${t}ms;--d:${d}ms"><g class="ci-bg" style="transform-origin:${bx}px 130px"><path class="ci-kb" d="${p}"/><path d="${p}" fill="#fff"/></g></g>`};
 return`<div class="ci" data-who="${who}" style="--cic:${CIC[who]||CIC.futaba}"><svg viewBox="0 0 ${V} 240">
  ${pose('I5',0,50)}${pose('I4',50,50,full)}${pose('I3',100,50,full)}${pose('I2',150,34,full)}${pose('I1',184,34,full)}${pose('A5',218,34,full)}${hold()}${bang('B3',100,50,'')}${bang('B2',150,34,'')}${bang('B1',184,34,'')}${bang('B0',218,0,'ci-hold')}
  ${pose('A5',0,34,full,'ci-x')}${pose('O1',34,34,full,'ci-x')}${pose('O2',68,34,full,'ci-x')}${pose('O3',102,66,full,'ci-x')}${pose('O4',168,66,full,'ci-x')}${pose('O5',234,66,'','ci-x')}${bang('B1',0,68,'ci-x')}${bang('B2',68,34,'ci-x')}${bang('B3',102,66,'ci-x')}</svg></div>`};
/* who cuts in on which header. The cog on each header can change it */
const WHO={todo:'ren',courses:'joker',schedule:'makoto',database:'futaba',reminders:'morgana',goals:'ann'},CAST={futaba:'Futaba',joker:'Joker',ren:'Glasses',morgana:'Morgana',ann:'Ann',makoto:'Makoto'};
{const h0=headerDef;headerDef=function(id){const D=h0(id),h=HD[id]||{t:id},wide=!!h.msg,t0=D.tick;D.o={...D.o,who:'auto'};D.f=[...D.f,['who','Cut-in',{auto:'Default',...CAST}]];
 D.tick=function(put,...a){const r=t0.call(this,put,...a);const wh=CAST[a[0]&&a[0].who]?a[0].who:WHO[id]||'futaba';put('zci',cutin(D.W,wh)+`<div class="cct${wide?'':' ci-sm4'}" style="--cic:${CIC[wh]}${!wide&&wh==='morgana'?';scale:.84;transform-origin:0 100%':''}"><div class="ab ls" data-m="${wide?400:206}" data-r="-3" style="position:relative;height:${wide?76:48}px;transform-origin:0 50%">${letters(h.t,h.r||autoRec(h.t,h.t.length),wide?60:36,h.seed%50)}</div></div>`);return r};
 D.on=(el)=>{let tm=0,f=0,t=0;const C=el.classList,
  /* left before the tear opened: just drop it, there is nothing to close yet */
  off=()=>{if(!C.contains('eyes'))return;C.remove('eyes');clearTimeout(tm);if(performance.now()-t<100)return;C.add('eyex');tm=setTimeout(()=>C.remove('eyex'),310)};
  el.addEventListener('mouseenter',()=>{if(el.querySelector('.set:not([hidden])'))return;clearTimeout(tm);C.remove('eyex');C.add('eyes');t=performance.now()});el.addEventListener('mouseleave',off);
  el.addEventListener('click',e=>{if(e.target.closest('.cog'))off()});
  el.addEventListener('mousemove',e=>{if(f)return;f=requestAnimationFrame(()=>{f=0;const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;el.style.setProperty('--lx',((x-.5)*5).toFixed(1)+'px');el.style.setProperty('--ly',((y-.5)*2.5).toFixed(1)+'px')})})};
 return D}}
