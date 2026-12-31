/* SEMESTER: a subway route map. One stop per week, a diamond for the break, and the Morgana bus that has got as far as you have. The place is Mementos, the subway under the city.
   Hover: the bus rides in and the tunnel rushes past. Point at a stop and the board shows its dates. Only the bus is clickable: it jumps. */
const TOWN=(()=>{const r=(x,y,w,c)=>`<polygon points="${x},${y} ${x+w},${y-5} ${x+w},700 ${x},700" class="${c}"/>`,
 pole=(x,h)=>`<path d="M${x} 700L${x+6} ${h}" stroke-width="9" class="t1"/><path d="M${x-26} ${h+22}l66 -6M${x-20} ${h+46}l56 -5" stroke-width="6" class="t1"/>`,
 wire=(x1,y1,x2,y2,d)=>`<path d="M${x1} ${y1}Q${(x1+x2)/2} ${(y1+y2)/2+d} ${x2} ${y2}" stroke-width="3" class="t1"/>`;
 const P=[[-420,40],[-150,24],[130,34],[420,14],[700,36],[980,20],[1250,34]];let s='';
 [[-460,110,130],[-300,70,90],[-190,128,120],[-50,84,100],[70,120,150],[236,64,84],[336,104,130],[486,76,96],[600,118,140],[760,60,90],[870,110,150],[1040,80,110],[1170,120,140]].forEach(([x,y,w],i)=>{s+=r(x,y,w,i%2?'z1':'z2');if(i%2)s+=`<path d="M${x+w*.3} ${y-2}v-26M${x+w*.3-10} ${y-20}h20" stroke-width="5" class="t1"/>`});
 let w='';P.forEach(([x,h],i)=>{w+=pole(x,h);const n=P[i+1];if(n)w+=wire(x-20,h+18,n[0]-20,n[1]+18,44)+wire(x+36,h+14,n[0]+36,n[1]+14,50)+wire(x+30,h+40,n[0]-16,n[1]+42,40)});
 return`<g class="fa3">${s}</g><g class="fa1">${w}</g>`})();
/* where each stop sits. The line steps up and down like a printed route map */
/* where the stops go. Whatever the bus is standing at (a week, the mid-semester break, or the bay before week 1 / after week 12) gets elbow room, and
   the other stops share what is left evenly. at: -1 before, 0 during, 1 after. wk: the bus's week, 0 when it is at the break */
const LAY=(at,bk,wk)=>{const a=at<0?164:at>0?34:64,z=at<0?846:at>0?714:816,G=Array.from({length:11},(_,i)=>{const k=i+1,br=k===bk;return at?[0,br?52:0]:br&&!wk?[166,0]:k===wk||k===wk-1?[84,br?44:0]:[0,br?48:0]});
 const fix=G.reduce((t,g)=>t+g[0]+g[1],0),b=(z-a-fix)/G.filter(g=>!g[0]).length,x=[a];G.forEach(g=>x.push(x[x.length-1]+(g[0]||b)+g[1]));
 const l=x[bk-1]+(!at&&wk===bk?56:24),r=x[bk]-(!at&&wk===bk+1?56:24);return{x,brk:(l+r)/2,bus:at<0?66:at>0?806:wk?x[wk-1]:(l+r)/2}};
const LOW=248,HI=216,STX=(k,L)=>L.x[k],STY=k=>k/3%2<1?LOW:HI;
const lineD=bk=>{let d=`M-1400 ${LOW}`,y=LOW;for(let k=1;k<12;k++){const Y=STY(k);if(Y!==y){const m=(STX(k-1,bk)+STX(k,bk))/2;d+=`H${m-22}L${m+22} ${Y}`;y=Y}}return d+'H2600'};
const lineAt=(x,bk)=>{for(let k=1;k<12;k++){const a=STX(k-1,bk),b=STX(k,bk);if(x>=a&&x<=b){const m=(a+b)/2;return STY(k)===STY(k-1)?STY(k):STY(k-1)+(STY(k)-STY(k-1))*Math.max(0,Math.min(1,(x-m+22)/44))}}return x<STX(0,bk)?LOW:HI};
const lineLen=(x,B)=>{let L=0,px=-1400,py=LOW;const go=(X,Y)=>{if(px>=x)return;if(X>x){const f=(x-px)/(X-px);Y=py+(Y-py)*f;X=x}L+=Math.hypot(X-px,Y-py);px=X;py=Y};for(let k=1;k<12;k++)if(STY(k)!==STY(k-1)){const m=(STX(k-1,B)+STX(k,B))/2;go(m-22,STY(k-1));go(m+22,STY(k))}go(2600,HI);return L};
/* click the bus: it crouches, leaps like a cat, lands with a bounce, and the stops hop outwards from where it came down. Every second jump is a somersault */
const busJump=(el,b,flip)=>{const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,T=(y,x,r,a,c)=>`translate(${x}px,${y-26}px) rotate(${r}deg) translate(0,26px) scale(${a},${c})`;
 if(calm)return b.animate([{transform:'none'},{transform:T(0,0,0,1.1,.86),offset:.4},{transform:'none'}],{duration:260});
 const up='cubic-bezier(.15,.7,.4,1)',dn='cubic-bezier(.6,0,.9,.45)',h=flip?-92:-74,D=flip?1080:960,z=flip?-360:0,F=[[0,0,0,0,1,1,'cubic-bezier(.3,0,.3,1)'],[.15,0,-5,0,1.2,.66,'cubic-bezier(.4,0,.6,1)'],[.2,0,-5,0,1.22,.62,up],[.28,h*.6,0,flip?-90:-20,.84,1.22,up],[.41,h,4,flip?-200:-4,1,1,dn],[.54,0,0,flip?z:12,.9,1.14,'ease-out'],[.6,0,0,z,1.26,.64,up],[.71,-24,0,z-4,.95,1.08,dn],[.81,0,0,z,1.12,.84,up],[.88,-7,0,z,.99,1.03,dn],[.94,0,0,z,1.04,.95,'ease-out'],[1,0,0,z,1,1]];
 const A=b.animate(F.map(([o,y,x,r,a,c,e])=>({offset:o,transform:T(y,x,r,a,c),easing:e||'linear'})),{duration:D}),at=D*.55;
 const B=b.getBoundingClientRect(),mid=B.left+B.width/2,w=B.width||1;
 el.querySelectorAll('.wk:not(.now),.bkm:not(.now)').forEach(s=>{const r=s.getBoundingClientRect(),d=Math.abs(r.left+r.width/2-mid)/w;s.animate([{translate:'0 0'},{translate:`0 ${-Math.max(5,26-d*4)}px`,offset:.4,easing:dn},{translate:'0 0'}],{duration:300,delay:at+d*55,easing:up})});
 /* paper scraps kicked out from under the wheels */
 [[-62,-20,14],[-46,-38,10],[-74,-4,9],[62,-20,14],[46,-38,10],[74,-4,9]].forEach(([x,y,s],i)=>{const q=document.createElement('i');q.className='mdu';q.style.cssText=`width:${s}px;height:${s}px`;b.parentNode.append(q);q.animate([{transform:`translate(${x*.4}px,0) rotate(0)`,opacity:1},{transform:`translate(${x}px,${y}px) rotate(${x*3}deg)`,opacity:1,offset:.6},{transform:`translate(${x*1.25}px,${y*.5}px) rotate(${x*5}deg) scale(.2)`,opacity:1}],{duration:340,delay:at,easing:'cubic-bezier(.1,.7,.4,1)'}).onfinish=()=>q.remove()});
 return A};
/* what the sign under a parked bus says. Click the bus and he changes his mind */
const NBUS=[['NEXT BUS TO UNI: #','ALL ABOARD ON #','ENGINE OFF UNTIL #'],['LAST STOP, ALL OFF!','NO MORE BUSES, GO HOME','BUS IS OFF DUTY']];
Object.assign(W.semester,{v2:1,flat:1,bg:'k',back:()=>'',
 art:()=>'<rect x="-2000" y="-2000" width="5000" height="5000" fill="var(--k)"/>'+
  /* the rest of the network: other lines, blocks and a river, all quiet */
  `<g class="mtun"><g class="mtz">${Array.from({length:9},(_,k)=>{const r=34*Math.pow(1.5,k),q=[[-1,1],[-1,-.35],[-.62,-.9],[.62,-.9],[1,-.35],[1,1]].map(([x,y])=>(470+x*r).toFixed(1)+' '+(150+y*r*.82).toFixed(1));return`<path d="M${q.join('L')}" stroke-width="${(r*.09).toFixed(1)}"/>`}).join('')}${/* extras: a thin ring and rungs between the big ones, and a light that runs out of the tunnel */''}${Array.from({length:9},(_,k)=>{const Q=(r,s)=>[[-1,1],[-1,-.35],[-.62,-.9],[.62,-.9],[1,-.35],[1,1]].map(([x,y])=>[470+x*r*s,150+y*r*.82*s]),r=34*Math.pow(1.5,k),A=Q(r,1.05),B=Q(r,1.44),C=Q(r,1.24),j=q=>q.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L');return`<path class="mth" d="M${j(C)}" stroke-width="${(r*.016).toFixed(1)}"/><path class="mth" d="${A.map((a,i)=>`M${a.map(v=>v.toFixed(1)).join(' ')}L${B[i].map(v=>v.toFixed(1)).join(' ')}`).join('')}" stroke-width="${(r*.03).toFixed(1)}"/><path class="mtp" style="--n:${k}" d="M${j(Q(r,1))}" stroke-width="${(r*.05).toFixed(1)}"/>`}).join('')}</g></g><g class="net"><path class="nb" d="M-900 -40L120 -40 210 60 210 130 330 250 330 900H-900zM700 -900L700 40 800 140 1900 140V-900z"/><path class="nrun" d="M-1500 60H300L560 320V900"/><path class="nrun r2" d="M2600 100H700L600 0V-900"/><path class="nrun r3" d="M-1500 360H700L820 240V-900"/><path class="riv" d="M-1500 150H90L260 -20H520L700 160H1000L1150 10H2600"/><g class="fa3"><path class="n1" d="M-1500 60H300L560 320V900M420 -900V60L640 280H2600M-1500 300H20L380 -60V-900"/><path class="n2" d="M-1500 20H560L720 180V900M980 -900V80L820 240 700 360H-1500M600 -900V0L700 100H2600"/></g>${[[150,60],[300,60],[420,20],[500,20],[640,280],[90,230],[760,160],[840,100]].map(([x,y])=>`<rect x="${x-7}" y="${y-7}" width="14" height="14" transform="rotate(45 ${x} ${y})" class="ns"/>`).join('')}</g>`,
 tick(put,o,el,st){const p=phase(today()),pk=st.i,S0=num(p.s.start),bk=p.s.before,big=p.big.toUpperCase(),ws=k=>S0+(k-1+(k>bk?1:0))*7*DAY,f=n=>show(n,{day:'numeric',month:'short'}),sn=p.s.name.slice(-1);
  const inW=!p.brk&&p.big.startsWith('Week'),at=p.brk||inW?0:today()<ws(1)?-1:1,Y=LAY(at,bk,p.brk||at?0:p.wk),bx=Y.brk,tx=Y.bus,D=lineD(Y);
  put('ln',`<svg class="rte" viewBox="0 0 880 290"><path d="${D}" class="ln0"/><path d="${D}" class="ln1"/></svg>`);const trn=`<div class="trn${p.brk?' br':at?' prk':''}" style="offset-path:path('${D}');--to:${lineLen(tx,Y).toFixed(0)}px"><button class="mjp" data-n="${p.brk?13:inW?p.wk:0}" aria-label="Make the bus jump"><svg viewBox="0 0 120 56">${monabus(-8,-46,.33)}<path class="mhb" transform="translate(-8 -46) scale(.33)" d="${MONABUS.sil}"/></svg>${at?'':`<b>${p.brk?'休':p.wk}</b>`}</button></div>`;
  put('n',`<div class="hd" style="left:26px;top:${big.length>10?70:64}px">${word(big,big.length>10?66:80,530,big.length,inW||p.brk?1:0,-2)}</div>`);
  put('tp',`<div class="tg" style="left:22px;top:12px;rotate:-2deg;font-size:21px">${p.s.name} ${p.s.start.slice(0,4)}</div><div class="tg dk jp" style="left:250px;top:10px;rotate:2deg">第${sn}学期</div>`);
  const span=(n,x=0)=>{const a=ws(n)+x,b=a+4*DAY,A=f(a),B=f(b);return A.replace(/\d+/,'')===B.replace(/\d+/,'')?A.match(/\d+/)[0]+' to '+B:A+' to '+B};let m;
  if(pk===13)m=['','Mid-sem break',span(bk,7*DAY)];
  else if(pk){const d=Math.round((ws(pk)-today())/DAY);m=d>0?[String(d),(d===1?'day':'days')+' until week '+pk,span(pk)]:d>-7?['NOW','week '+pk,span(pk)]:['DONE','week '+pk,span(pk)]}
  else{const r=p.note.match(/^(\d+) (days?) (.+)$/);m=r?[r[1],(r[2]+' '+r[3]).replace('O Week','O\u00a0Week'),'']:['',p.note,'']}
  /* how far through teaching you are, from the first Monday of week 1 to the end of week 12 */
  const pc=Math.round(100*Math.max(0,Math.min(1,(today()-ws(1))/(ws(12)+5*DAY-ws(1)))));
  const hot=!pk&&(p.big==='Exams'||p.big==='SWOTVAC');
  /* station name board */
  put('nt',`<div class="note it${hot?' hot':''}"><div class="nm${m[0]?'':' solo1'}">${m[0]?`<b class="${m[0].length>2?'w':''}">${m[0]}</b>`:''}<span>${m[1]}${m[2]?`<small>${m[2]}</small>`:''}</span></div><i class="nbar${pc>70?' lf':''}" style="--pc:${pc}%"><em>${pc}%</em></i></div>`);
  let h='';for(let k=0;k<12;k++){const n=k+1,done=n<p.wk||p.wk>=13,now=inW&&n===p.wk;h+=`<div class="wk${done?' dn':''}${now?' now':''}" data-n="${n}" style="--n:${k};left:${STX(k,Y)-24}px;top:${STY(k)-24}px" role="img" aria-label="Week ${n}, ${span(n)}"><b>${n}</b></div>`}
  h+=`<div class="bkm it${p.brk?' now':''}" style="left:${bx-17}px;top:${lineAt(bx,Y)-17}px" data-n="13" role="img" aria-label="Mid-semester break, ${span(bk,7*DAY)}"><b>休</b></div>`+trn+(at?`<div class="tg nxb" style="left:${at<0?(STX(2,Y)+STX(6,Y))/2:Y.bus-8}px">${NBUS[at<0?0:1][(st.nb||0)%3].replace('#',f(ws(1)).toUpperCase().replace(/([A-Z]{3})[A-Z]+/,'$1'))}</div>`:'');put('wk',h);
  if(st.rl){st.rl=0;wave(el,'.note',12,1.08)}return 6e4},
 on(el,o,st,re){let tm;const go=n=>{if((st.i||0)===n)return;st.i=n;st.rl=1;re()};
  /* the short wait stops the board flashing back to the countdown between two stops */
  el.addEventListener('mouseover',e=>{const b=e.target.closest('.wk,.bkm,.mjp');clearTimeout(tm);if(b)go(+b.dataset.n);else tm=setTimeout(go,180,0)});el.addEventListener('mouseleave',()=>{clearTimeout(tm);go(0)});
  let J=null,k=0;el.addEventListener('click',e=>{const b=e.target.closest('.mjp');if(!b)return;if(e.detail)b.blur();if(J&&J.playState==='running')return;J=busJump(el,b,k++%2);if(el.querySelector('.nxb')){st.nb=(st.nb||0)+1;setTimeout(re,560)}})}});
