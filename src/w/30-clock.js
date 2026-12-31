/* CLOCK: four faces, each with its own layout. The time AND the part of the day are always on screen. */
const WD=['SUN','MON','TUE','WED','THU','FRI','SAT'];
/* .sil: rooftops and power lines behind the city face. Drop art in here: about 440 x 230 units */
const SKYLINE=`<g class="sil" transform="translate(-10 -10) scale(.62)">${TOWN}</g>`;
const dstr=()=>{const d=new Date(today());return WD[d.getUTCDay()]+' '+d.getUTCDate()+'/'+(d.getUTCMonth()+1)};
/* the date with seven small dots under it, Monday to Sunday: gone by, today, still to come */
/* the seven days under the date. Give it a drawing function and every clock gets its own marks: 0 gone, 1 today, 2 still to come */
const dday=mark=>{const n=(new Date(today()).getUTCDay()+6)%7;return`<span class="wdw">${dstr()}<i class="wdt" aria-hidden="true">${[0,1,2,3,4,5,6].map(k=>mark?`<svg class="wdg${k===n?' wdn':k<n?' wdp':''}" viewBox="0 0 20 16">${mark(k<n?0:k===n?1:2,k)}</svg>`:`<u class="${k===n?'wdn':k<n?'wdp':''}"></u>`).join('')}</i></span>`};
const kday=()=>KJ[new Date(today()).getUTCDay()];
const ss=t=>':'+String(t.x).padStart(2,'0');
/* part of the day on a plate; bigger words wrap */
const plate=(t,st,cls='')=>`<div class="tg pt ${cls}${part(t.h)[1].split(' ').some(x=>x.length>7)?' lg':''}" style="${st}"><b>${cls.includes('col')?part(t.h)[1].replace(' ','<br>'):part(t.h)[1]}</b><span>${part(t.h)[2]}</span></div>`;
const tword=(o,t,px,m,x,y,r=-3,st='')=>{const s=hhmm(o,t);return`<div class="ab ls it" data-m="${m}" data-r="${r}" style="left:${x}px;top:${y}px;height:${Math.round(px*1.24)}px;transform-origin:0 50%;${st}">${letters(s,timeRec(s),px,3)}</div>`};
const SKY={d:'color-mix(in srgb,var(--i) 34%,#000)',i:'var(--i)',p:'color-mix(in srgb,var(--i) 80%,var(--p))',q:'color-mix(in srgb,var(--i) 58%,var(--p))'};
/* what comes after this part of the day, and when */
const nextPart=t=>{const p=part(t.h);let h=t.h+1;while(part(h%24)===p&&h<t.h+24)h++;const m=h*60-t.h*60-t.m;const N=part(h%24)[1];return(N==='EARLY MORNING'?'MORNING':N)+' IN '+(m>=60?Math.floor(m/60)+'H ':'')+(m%60?m%60+'M':'')};
Object.assign(W.clock,{v2:1,flat:1,bg:'i',back:()=>'',on:null,
 art:o=>(FACE[o.face]||FACE.moment).art(),
 tick(put,o,el){const t=now(),sec=(today()-day0)/1e3+t.h*3600+t.m*60+t.x,all=(c,a)=>el.querySelectorAll('.'+c).forEach(g=>g.style.transform=`rotate(${a}deg)`);all('hx',sec*6);all('hm',Math.floor(sec/60)*6+(t.x/10));all('hh',sec/120);
  if(!FACE[o.face])o.face='moment';el.dataset.face=o.face;if(o.face!=='moment')el.style.removeProperty('--sky');FACE[o.face].tick(put,o,t,el);return 1e3}});
