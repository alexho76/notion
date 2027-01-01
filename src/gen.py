import os,glob
HERE=os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
src=open('legacy_widgets_source.html',encoding='utf-8').read()
def cut(a,b): i=src.index(a); return src[i:src.index(b,i)]
dates=cut('/* Monash 2027','const QUOTES').replace("{name:'Semester 2',start","{name:'Semester 2',oweek:'2027-07-19',start"); quotes=cut('const QUOTES','/* seeded'); place=cut('async function findPlace','function mount')
B=open('board.html',encoding='utf-8').read()
ic=B[B.index('const IC={'):B.index('const sil=')]
def tok(s):
    for a,b in {'#0b0b14':'var(--k)','#f2f3ff':'var(--w)','#a9adff':'var(--p)','#3d38e0':'var(--i)','#17146b':'var(--d)','#dfe1f5':'var(--q)','#6f6cff':'var(--n)','#7d7ff0':'var(--m)'}.items(): s=s.replace(a,b)
    return s
shards=tok(B[B.index('function shards'):B.index('const dots=')]).replace('stop-color="#fff"','stop-color="var(--hi)"')
dots=B[B.index('const dots='):B.index('const bars=')]
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Uni widgets</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alegreya:wght@700;800&family=Anton&family=Archivo+Black&family=Arsenal:wght@700&family=Dela+Gothic+One&family=DotGothic16&family=Rubik+Mono+One&family=Special+Elite&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--page:#191919;--ok:#3ed598;--warn:#ffc02e;--bad:#ff6a3d}
*{box-sizing:border-box;margin:0}html,body{height:100%}
body{background:var(--page);color:#f4f4f6;font-family:"DotGothic16",sans-serif}
button,input{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--p,#fff);outline-offset:2px}
.s{position:relative;overflow:hidden;width:100%;height:100%;isolation:isolate}
.s>svg{position:absolute;inset:0;width:100%;height:100%}
.fr{position:absolute;left:50%;top:50%;transform-origin:0 0}
.s{--rk:var(--k);--lt:var(--w)}.s[data-day='1']{--rk:var(--w);--lt:var(--k)}
/* three shades far enough apart for a screen without HDR */.room .rb{fill:color-mix(in srgb,var(--i) 74%,var(--p))}.room .rg{fill:color-mix(in srgb,var(--i) 90%,var(--rk))}.room .rr{fill:color-mix(in srgb,var(--i) 44%,var(--rk))}[data-day='1'] .room .rb{fill:color-mix(in srgb,var(--i) 40%,var(--p))}[data-day='1'] .room .rg{fill:color-mix(in srgb,var(--i) 68%,var(--p))}[data-day='1'] .room .rr{fill:color-mix(in srgb,var(--i) 98%,var(--rk))}
.fut .fa{fill:color-mix(in srgb,var(--rk) 40%,var(--i))}.fut .fe{fill:color-mix(in srgb,var(--lt) 28%,var(--i))}
.fr>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.ab{color:var(--w);position:absolute;white-space:nowrap;transform-origin:0 50%}
.ab b{font-family:"Archivo Black";font-weight:400}
.ls{display:flex;align-items:center}
.l{display:inline-flex;align-items:center;justify-content:center;line-height:1;margin-right:-3px;position:relative}
.gap{width:26px}

.ab.tag{color:var(--k)}.tag{background:var(--w);color:var(--k);padding:3px 12px 5px}
.tag.hard{box-shadow:6px 6px 0 var(--k)}
.act{all:unset;cursor:pointer;font-family:"Archivo Black";font-size:19px;padding:7px 18px 8px;background:var(--HOT);color:var(--HT);clip-path:polygon(4% 8%,100% 0,95% 100%,0 90%);transition:translate .29s,scale .29s;filter:drop-shadow(3px 3px 0 var(--k))}
.act.go{background:var(--HOT);color:var(--HT)}
.act:hover{translate:3px -2px;scale:1.3;rotate:-7deg}.act:focus-visible{outline:3px solid var(--p)}
.mini{all:unset;position:absolute;cursor:pointer;box-sizing:border-box;text-align:center;font:400 19px/1 'Archivo Black';background:var(--k);color:var(--w);border:2px solid var(--w);transition:translate .29s cubic-bezier(.25,1.25,.4,1),background .20s}
.mini:hover,.mini[aria-pressed=true]{background:var(--HOT);color:var(--HT);translate:0 -4px}.mini:focus-visible{outline:3px solid var(--HOT);outline-offset:2px}
.ghost{background:none;border:0;color:transparent}.ghost:hover,.ghost[aria-pressed=true]{background:none;color:transparent}
.dd{all:unset;cursor:pointer;text-align:center;padding:5px 0;transition:scale .24s}.dd:hover{background:var(--k);color:var(--w)}.dd[aria-pressed=true]{background:var(--p);color:var(--PT)}.dd:focus-visible{outline:2px solid var(--i)}
.hit{all:unset;position:absolute;inset:0;cursor:pointer}
.s[data-w=calendar] .fr>svg{overflow:visible}.s[data-w=calendar] .pad.kd{transition:transform .4s cubic-bezier(.5,0,.3,1)}.s[data-w=calendar]:hover .pad.kd{transform:translateX(var(--kx,0px)) rotate(3deg);transition-duration:.5s;transition-timing-function:cubic-bezier(.6,0,.2,1)}.s[data-w=calendar] .sw{transform:translateX(300px);transition:transform .4s cubic-bezier(.5,0,.3,1)}.s[data-w=calendar]:hover .sw{transform:translateX(var(--e));transition-duration:.5s;transition-timing-function:cubic-bezier(.6,0,.2,1)}.fr svg,.fr .ab{pointer-events:none}.fr .l{pointer-events:auto;transition:translate .34s cubic-bezier(.25,1.25,.4,1),scale .34s cubic-bezier(.25,1.25,.4,1)}.fr .l:hover{translate:0 -8px;scale:1.4;rotate:10deg;z-index:5}.act,.mini{z-index:6}
.hit:focus-visible{outline:4px solid var(--p);outline-offset:-6px}

/* Motion rules. Hover is a lever: it flips to an "on" pose, holds it, and drops back when you leave.
   The outline lights up, letters step out of line, shards push outward, a slash of colour wipes in behind.
   Layers move at different speeds, and everything lands within a fifth of a second. */
.wipe{--wb:var(--i);--wt:var(--i);position:absolute;top:0;bottom:0;left:-30%;width:130%;background:var(--wb);clip-path:polygon(0 0,0 0,-30% 100%,-30% 100%);transition:clip-path .55s cubic-bezier(.2,.8,.2,1)}
.wipe.alt{--wb:color-mix(in srgb,var(--i) 80%,#000);--wt:var(--wb)}
.wipe svg{position:absolute;inset:0;width:100%;height:100%}.s:hover .wipe,.s:focus-within .wipe{clip-path:polygon(0 0,130% 0,100% 100%,-30% 100%)}
.sh{transform-box:fill-box;transform-origin:12% 50%;transition:transform .24s cubic-bezier(.25,.9,.3,1)}
.s:hover .sh,.s:focus-within .sh{transform:scale(1.04)}
.slab,.slab>*,.pop,.tag,.l{transition:translate .34s cubic-bezier(.25,1.25,.4,1),rotate .34s cubic-bezier(.25,1.25,.4,1),scale .34s cubic-bezier(.25,1.25,.4,1),fill .20s}
.l{transition-delay:0s}
@media(prefers-reduced-motion:no-preference){}
@keyframes jit{0%{transform:rotate(var(--r)) translateY(var(--dy))}25%{transform:rotate(calc(var(--r) - 2deg)) translate(-1.5px,calc(var(--dy) + 1.5px))}50%{transform:rotate(calc(var(--r) + 2deg)) translate(1.5px,calc(var(--dy) - 1px))}75%{transform:rotate(calc(var(--r) - 1deg)) translate(-1px,calc(var(--dy) - 1.5px))}}
.s:hover .slab,.s:focus-within .slab{translate:5px -4px}
.s:hover .slab>.ed,.s:focus-within .slab>.ed{translate:-6px -4px;fill:var(--HOT)}
.s:hover .slab>.un,.s:focus-within .slab>.un{translate:9px 9px}
.s:hover .l,.s:focus-within .l{translate:2px -9px;scale:1.1;rotate:4deg}
.s:hover .l:nth-child(even),.s:focus-within .l:nth-child(even){translate:-2px 6px;scale:1.05;rotate:-5deg}
.s:hover .l:nth-child(3n),.s:focus-within .l:nth-child(3n){translate:3px -5px;scale:1.16;rotate:-3deg}
.s:hover .l:nth-child(5n),.s:focus-within .l:nth-child(5n){translate:-3px 8px;scale:.96;rotate:7deg}
.s:hover .pop,.s:focus-within .pop{translate:-3px -3px;rotate:-1.5deg}
.s[data-w=calendar]:hover .l:not(:hover),.s[data-w=calendar]:focus-within .l:not(:hover){translate:none;scale:1;rotate:none}
.fr .ab.tag{pointer-events:auto;transition:scale .34s cubic-bezier(.2,2,.4,1)}.fr .ab.tag:hover{scale:1.45;rotate:-9deg}
.hand{transition:transform .34s cubic-bezier(.25,1.25,.4,1)}
.win{fill:var(--n)}.win.on{fill:var(--p)}.win.now{fill:var(--HOT)}
.cut{position:absolute;inset:0;z-index:12;pointer-events:none;background:var(--ca);clip-path:polygon(-40% 0,-40% 0,-70% 100%,-70% 100%)}
@media(prefers-reduced-motion:no-preference){
 .slab{animation:slam .26s cubic-bezier(.2,1.6,.4,1) backwards}
 .l{animation:drop .22s calc(var(--n0)*32ms + 80ms) cubic-bezier(.2,1.7,.4,1) backwards}
 .cut{animation:slash .36s var(--cd,0ms) cubic-bezier(.7,0,.3,1) both}
}
@media(prefers-reduced-motion:reduce){.s *{transition:none!important}}
@keyframes slam{from{translate:-140px 0;opacity:0}}
@keyframes drop{from{translate:0 -46px;scale:1.5;opacity:0}}
@keyframes tick{from{translate:0 -22px;scale:1.18}}
@keyframes slash{0%{clip-path:polygon(-40% 0,-40% 0,-70% 100%,-70% 100%)}45%{clip-path:polygon(-40% 0,140% 0,110% 100%,-70% 100%)}55%{clip-path:polygon(-40% 0,140% 0,110% 100%,-70% 100%)}100%{clip-path:polygon(140% 0,140% 0,110% 100%,110% 100%)}}

.cog{position:absolute;top:6px;right:8px;width:38px;height:38px;border:0;background:none;color:#fff;cursor:pointer;display:grid;place-items:center;padding:0;z-index:9;transition:scale .15s cubic-bezier(.2,1.6,.4,1)}
.cog svg{width:30px;height:30px;overflow:visible;filter:drop-shadow(2px 0 0 #0b0b0b) drop-shadow(-2px 0 0 #0b0b0b) drop-shadow(0 2px 0 #0b0b0b) drop-shadow(0 -2px 0 #0b0b0b) drop-shadow(2px 2px 0 #0b0b0b) drop-shadow(-2px -2px 0 #0b0b0b)}
.hka:hover::after,.hkb:hover::before{content:'';position:absolute;inset:var(--hk);z-index:-1;pointer-events:auto}
.cog[aria-expanded=false] svg{animation:cgr 7s linear infinite}
.cog:hover{scale:1.3}.cog:hover svg{animation:cgr .9s linear infinite}
@keyframes cgr{to{rotate:360deg}}
@media(hover:hover){.solo .cog{opacity:0}.solo:hover .cog,.solo .cog:focus-visible,.solo .cog[aria-expanded=true]{opacity:1}}
.set{position:absolute;inset:0;z-index:8;background:var(--k);color:var(--w);padding:clamp(18px,5%,34px) clamp(46px,15%,300px) clamp(90px,16%,190px) clamp(30px,6%,60px);overflow:hidden;display:flex;flex-direction:column;justify-content:center;gap:8px;font-size:15px}
.set[hidden]{display:none}
.ths{display:flex;flex-wrap:wrap;gap:7px;padding-right:36px}
.th{width:26px;height:26px;padding:0;border:2px solid #8888;cursor:pointer;background:linear-gradient(135deg,var(--a) 50%,var(--b) 50%);transform:skewX(-8deg)}
.th[aria-pressed=true]{outline:3px solid var(--w);outline-offset:1px}
.f{display:flex;align-items:center;gap:10px}.f>span{flex:none;min-width:52px}
.f input:not([type=checkbox]){flex:1;min-width:0;width:100%;background:var(--q);color:var(--BX);border:0;padding:4px 8px;height:28px;color-scheme:light}
.f select{flex:1;background:var(--q);color:var(--BX);border:0;padding:4px 8px;height:28px;font:inherit}
.f textarea{flex:1;min-width:0;resize:none;background:var(--q);color:var(--BX);border:0;padding:6px 8px;font:inherit;line-height:1.25}.f input[type=file]{padding:0!important;font-size:13px}
.f input[type=checkbox]{width:18px;height:18px;accent-color:var(--i)}
.md{display:flex;gap:6px}.md[hidden]{display:none}.md button{border:0;padding:4px 10px 5px;background:var(--q);color:var(--BX);cursor:pointer}.md button[aria-pressed=true]{background:var(--i);color:var(--ON)}
.knob{position:absolute;left:0;top:0;width:440px;height:120px;transition:transform .34s cubic-bezier(.25,1.25,.4,1)}[data-day='1'] .knob{transform:translateX(-212px)}
.sw .nite,[data-day='1'] .sw .dayt{opacity:1}.sw .dayt,[data-day='1'] .sw .nite{opacity:0}
.msg{font-size:14px;overflow-wrap:anywhere}.msg:empty{display:none}
.copy{align-self:flex-start;margin-top:auto;font-size:14px;padding:5px 14px 6px;flex:none}
@media(max-height:130px){.solo .set{flex-flow:row wrap;align-items:center;gap:6px 14px;padding:7px 10px}.solo .copy{margin-top:0}.solo .ths{padding-right:0}.solo .th{width:22px;height:22px}}

.gal{max-width:1240px;margin:auto;padding:30px 20px 60px}
.top{display:flex;flex-wrap:wrap;gap:10px 12px;align-items:center;margin:0 0 26px}
.top p{flex-basis:100%;font-size:17px;opacity:.75}
.tabs{display:flex;flex-wrap:wrap;gap:10px 12px;flex:1}
body.day{--page:#fff;color:#17131f}body.day .pick[aria-pressed=true]{outline-color:#17131f}
.sm{all:unset;cursor:pointer;position:relative;width:104px;height:44px;flex:none;background:#17131f;border:3px solid #fff;transform:skewX(-8deg);box-sizing:border-box}
body.day .sm{background:#fff;border-color:#17131f}
.sm:focus-visible{outline:3px dashed currentColor;outline-offset:3px}
.sm i{position:absolute;top:0;left:0;width:49px;height:38px;background:var(--now);transform:translateX(49px);transition:transform .34s cubic-bezier(.25,1.25,.4,1)}
.sm[aria-checked=false] i{transform:none}
.sm svg{position:absolute;top:5px;width:28px;height:28px;transform:skewX(8deg);fill:#fff}.sm svg:nth-of-type(1){left:10px}.sm svg:nth-of-type(2){left:60px}
body.day .sm[aria-checked=false] svg:nth-of-type(2){fill:#17131f}
.bar{padding:6px 8px;display:flex;align-items:center;gap:12px}
.pick{all:unset;cursor:pointer;font-family:"Archivo Black";font-size:15px;padding:8px 16px 9px;background:var(--a);color:var(--c);border-right:14px solid var(--b);transform:skewX(-8deg)}
.pick[aria-pressed=true]{outline:3px solid #fff;outline-offset:3px}.pick:focus-visible{outline:3px dashed #fff;outline-offset:3px}
.fg{margin:0;min-width:0;scroll-margin-top:18px}html{scroll-behavior:smooth}.fg figcaption{margin-top:8px;font-size:15px;line-height:1.35;color:#f4f4f6}.fg figcaption b{display:block;font:400 17px 'Archivo Black';letter-spacing:.02em}.fg figcaption span{opacity:.7}body.day .fg figcaption{color:#17131f}
/* Persona list and calendar widgets */
.cal{position:absolute;left:30px;top:142px;width:440px;transform:rotate(-3.5deg);transform-origin:0 0}
.cr{display:grid;grid-template-columns:repeat(7,1fr);border-bottom:4px solid var(--w);height:68px;align-items:end}
.cal.r6 .cr:not(.cn){height:55px}.cr.cn{height:30px;border:0;font:400 17px 'Archivo Black';color:var(--p);text-align:center}
.cd{all:unset;cursor:default;pointer-events:auto;text-align:center;font:400 43px/1 'Archivo Black';color:var(--w);opacity:.88;height:58px;position:relative;z-index:1;transition:translate .20s,scale .20s}
.cr.tw,.cr:has(.wn){position:relative}.wn{position:absolute;right:calc(100% + 6px);left:auto;bottom:12px;text-align:right;white-space:nowrap;font:400 12px/1 'Archivo Black';color:var(--HOT);pointer-events:none;transition:scale .34s cubic-bezier(.25,1.25,.4,1),rotate .34s cubic-bezier(.25,1.25,.4,1)}.wn{pointer-events:auto;padding:8px 6px;margin:-8px -6px;transform-origin:100% 55%;cursor:default}.wn:hover{scale:1.35;rotate:-8deg}.wn.bk:hover{scale:1.15;rotate:-6deg}.wn .ss{display:inline-block;font-style:normal;vertical-align:bottom;max-width:0;opacity:0;overflow:hidden;transition:max-width .3s cubic-bezier(.25,1.25,.4,1),opacity .2s}.wn:hover .ss{max-width:24px;opacity:1}
.cd.sa,.cd.su{color:var(--WK,var(--p));opacity:1}
.s[data-day='0'] .cd:hover{color:#000;text-shadow:none}.s[data-day='0'] .cd:not(.sa):not(.su):not(:hover),.s[data-day='0'] .cd.ps:not(:hover){color:#fff;opacity:1}.s[data-day='1'] .cd:not(.sa):not(.su):not(:hover),.s[data-day='1'] .cd.ps:not(:hover){color:#000;opacity:1}
.s[data-day='0'] .cr{border-bottom-color:#fff}.s[data-day='1'] .cr{border-bottom-color:#000}

.cd:hover{translate:0 -7px;scale:1.25;rotate:-12deg;z-index:5;opacity:1;color:var(--HOT);text-shadow:3px 3px 0 var(--k)}
.cd.td:not(.on){color:var(--HOT);opacity:1}
.cd.on:hover{color:var(--HT);text-shadow:none}
.cd.on{color:var(--HT);opacity:1}
.cd.on::before{content:'';position:absolute;inset:5px -2px 4px;background:var(--HOT);z-index:-1;clip-path:polygon(0 0,100% 0,100% 100%,0 100%);transform:rotate(-2deg)}
.cd.ps::after{content:'';position:absolute;inset:6px 3px 8px;background:var(--CX,#ff2a3a);pointer-events:none;z-index:2;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M8 10 Q45 40 94 90'/%3E%3Cpath d='M92 7 Q55 45 6 93'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M8 10 Q45 40 94 90'/%3E%3Cpath d='M92 7 Q55 45 6 93'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.cd.ps:nth-child(3n+2)::after{rotate:2deg;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M5 14 Q50 44 96 86'/%3E%3Cpath d='M95 11 Q48 50 9 95'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M5 14 Q50 44 96 86'/%3E%3Cpath d='M95 11 Q48 50 9 95'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.cd.ps:nth-child(3n)::after{rotate:-2deg;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M10 6 Q55 42 92 94'/%3E%3Cpath d='M90 9 Q50 52 12 96'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.2' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M10 6 Q55 42 92 94'/%3E%3Cpath d='M90 9 Q50 52 12 96'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.cd.td::after{content:'TODAY';position:absolute;left:50%;bottom:-6px;translate:-50% 0;font:400 11px 'Archivo Black';background:var(--w);color:var(--k);padding:1px 5px;z-index:2}

/* hover box: one rectangle behind the thing, shearing and distorting in steps, like the Persona menu highlight */
.cd:not(.on):hover::before,.pad.kd li:hover::before{content:'';position:absolute;inset:4px -5px 2px;background:#fff;z-index:-1;clip-path:polygon(var(--c0,0 0),var(--c1,100% 0),var(--c2,100% 100%),var(--c3,0 100%));transition:clip-path .15s linear}
.cd.on::before{clip-path:polygon(var(--c0,0 0),var(--c1,100% 0),var(--c2,100% 100%),var(--c3,0 100%));transition:clip-path .15s linear}
.cd:not(.on):hover{color:#1f0d4a;text-shadow:none}
.pad.kd li:hover::before{background:var(--HOT);inset:-4px -6px -4px -8px}
.pad.kd li{position:relative;z-index:0;cursor:default;white-space:nowrap}.pad.kd li:hover{color:var(--HT);scale:1.04;rotate:-2deg}.pad.kd li:hover b{color:var(--HT)}
@media(prefers-reduced-motion:reduce){.cd:hover::before,.pad.kd li:hover::before{animation:none}}
.dh{position:absolute;left:626px;top:106px;width:236px;box-sizing:border-box;background:var(--k);color:var(--w);font:400 25px 'Archivo Black';white-space:nowrap;padding:8px 16px;transform:rotate(-2deg);border:3px solid var(--w)}
.dh small{font:20px DotGothic16}.dh b{float:none;display:inline-block;vertical-align:middle;font:400 13px 'Archivo Black';background:var(--HOT);color:var(--HT);padding:3px 6px;margin:0 0 4px 6px}
.el{position:absolute;left:630px;top:172px;width:232px;margin:0;padding:0;list-style:none;color:var(--BX);font:21px/1.25 DotGothic16;max-height:104px;overflow:hidden}
.el li{padding-left:26px;position:relative;margin-bottom:6px}.el li::before{content:'';position:absolute;left:2px;top:4px;width:12px;height:12px;border:3px solid var(--k);border-radius:50%}.el li.no{opacity:.55}
.pad{position:absolute;left:588px;top:290px;width:272px;height:292px;box-sizing:border-box;background:var(--w);color:var(--k);border:6px solid var(--k);box-shadow:9px 9px 0 var(--i);transform:rotate(-3deg);padding:8px 14px}
.pad h4{margin:0;font:400 30px 'Archivo Black'}.pad h4 span{background:var(--m);color:var(--w);padding:0 4px}
.pad em{position:absolute;right:6px;top:10px;font:400 44px 'Anton';color:var(--bad);transform:rotate(-8deg);font-style:normal;letter-spacing:.02em}
.pad textarea{display:block;width:100%;height:158px;margin-top:6px;border:0;background:repeating-linear-gradient(transparent 0 29px,#0003 29px 30px);color:var(--k);font:400 19px/30px 'Special Elite',monospace;resize:none;outline:0;padding:0}
.du{position:absolute;inset:0;pointer-events:none;--dk:color-mix(in srgb,var(--HOT) 40%,#000)}
.dbg{position:absolute;left:6px;top:8px;width:428px;height:272px;background:#08060c;clip-path:polygon(0 7%,3% 0,100% 3%,98.5% 100%,1.5% 96%)}
.dl{position:absolute;left:30px;top:24px;font:400 21px 'Archivo Black';color:var(--HOT);text-shadow:2px 2px 0 var(--dk),3px 3px 0 #000;transform:rotate(-4deg);letter-spacing:.01em}
.dtt{position:absolute;left:26px;top:50px;width:268px;font-family:Anton,'Archivo Black';font-weight:400;line-height:.92;color:var(--HOT);transform:rotate(-4deg);transform-origin:left top;letter-spacing:.005em;
 text-shadow:1px 1px 0 var(--dk),2px 2px 0 var(--dk),3px 3px 0 var(--dk),4px 4px 0 var(--dk),5px 5px 0 var(--dk),6px 6px 0 var(--dk),7px 7px 1px #000}
.dnum{position:absolute;right:24px;top:34px;min-width:116px;height:106px;box-sizing:border-box;padding:0 14px;display:flex;align-items:center;justify-content:center;font-family:Anton,'Archivo Black';line-height:1;color:#0a0a0a;transform:rotate(7deg);
 clip-path:polygon(0 4%,94% 0,100% 88%,5% 100%);background-image:linear-gradient(135deg,rgba(255,255,255,.45) 0,rgba(255,255,255,0) 38%,rgba(0,0,0,.28) 100%);background-blend-mode:normal;filter:drop-shadow(1px 1px 0 var(--dk)) drop-shadow(2px 2px 0 var(--dk)) drop-shadow(3px 3px 0 var(--dk)) drop-shadow(4px 4px 0 var(--dk)) drop-shadow(5px 6px 0 #000)}
.dnum span{display:block;text-shadow:-2px -2px 0 rgba(255,255,255,.55),1px 1px 0 rgba(0,0,0,.45),2px 2px 0 rgba(0,0,0,.4),3px 3px 0 rgba(0,0,0,.3)}
.dstrip{position:absolute;left:12px;right:4px;bottom:42px;height:48px;padding:0 26px;display:flex;align-items:center;background:var(--HOT);color:#0a0a0a;font:400 19px 'Archivo Black';clip-path:polygon(0 10%,100% 0,98.5% 100%,1% 90%);transform:rotate(-2deg);white-space:nowrap;box-shadow:inset 0 -6px 0 rgba(0,0,0,.18)}
.mini:not(.ghost){background:var(--HOT);color:var(--HT);border:3px solid var(--k);box-shadow:4px 4px 0 var(--k)}.mini:not(.ghost):hover{translate:0 -2px}.mini:not(.ghost):active{translate:2px 2px;box-shadow:1px 1px 0 var(--k)}.mini.tdy{transform:rotate(-2deg)}
.dnum{transition:transform .34s cubic-bezier(.25,1.25,.4,1)}.dtt,.dstrip{transition:translate .34s cubic-bezier(.25,1.25,.4,1)}.fr:hover .dnum{transform:rotate(3deg) scale(1.07)}.fr:hover .dtt{translate:6px -2px}.fr:hover .dstrip{translate:-4px 0}
.dnext{position:absolute;right:20px;bottom:8px;background:var(--HOT);color:var(--HT);font:400 15px 'Archivo Black';padding:4px 12px;border:3px solid var(--k);box-shadow:3px 3px 0 var(--k);transform:rotate(-2deg)}
.wm{position:absolute;left:578px;top:426px;width:300px;height:150px;transform:rotate(-2deg);filter:drop-shadow(6px 6px 0 var(--i));transition:scale .34s cubic-bezier(.25,1.25,.4,1);--dk:color-mix(in srgb,var(--HOT) 40%,#000)}
.wm:hover{scale:1.03;rotate:1.2deg}
.wm::before{content:'';position:absolute;inset:0;background:#0e0816;clip-path:polygon(0 9%,100% 0,97% 100%,3% 93%)}
.wmb{position:absolute;left:-12px;top:-16px;width:64px;height:64px;border-radius:50%;background:#f6f6ff;color:#0e0816;font:400 16px 'Archivo Black';display:flex;align-items:center;justify-content:center;border:4px solid #0e0816;z-index:2}
.wmt{position:absolute;left:62px;top:14px;color:#f6f6ff;font:400 16px 'Archivo Black'}
.wmbar{position:absolute;left:22px;top:70px;width:150px;height:26px;background:#000;border:3px solid #f6f6ff}
.wmbar i{position:absolute;left:0;top:0;bottom:0;background:var(--HOT)}.wmbar u{position:absolute;top:-8px;bottom:-8px;width:4px;background:#f6f6ff;text-decoration:none}
.wmn{position:absolute;right:14px;top:50px;font:400 46px/1 Anton,'Archivo Black';color:var(--HOT);text-shadow:1px 1px 0 var(--dk),2px 2px 0 var(--dk),3px 3px 0 var(--dk),4px 4px 0 #000;transform:rotate(-3deg)}.wmn small{font-size:22px}
.wmd{position:absolute;left:22px;right:16px;bottom:14px;color:#f6f6ff;font:400 16px 'Special Elite',monospace}
.pad.kd{height:auto;min-height:440px;top:56px;left:524px;width:346px;padding:14px 22px}.pad.kd h4{font-size:37px;white-space:nowrap}.pad.kd .ph{position:absolute;right:-14px;top:-18px;font:400 16px 'Archivo Black';background:var(--k);color:var(--w);padding:4px 10px;transform:rotate(4deg);border:3px solid var(--w)}.pad.kd ul{list-style:none;margin:14px 0 0;padding:0;font:400 22px/1.3 'Special Elite',monospace}.pad.kd li{margin-bottom:16px}.pad.kd li b{display:inline-block;min-width:76px;text-align:right;font:400 23px 'Archivo Black';color:var(--m)}.pad.kd li.no{opacity:.55}.pad.kd li.pst::after{content:'';position:absolute;left:-4px;right:-2px;top:36%;height:14px;background:var(--CX,#ff2a3a);pointer-events:none;transition:none;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 14 Q40 6 100 10 T198 6'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 14 Q40 6 100 10 T198 6'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.pad.kd li.pst:nth-child(2n)::after{top:38%;rotate:-1.2deg;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 8 Q50 14 100 8 T198 12'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 8 Q50 14 100 8 T198 12'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.pad.kd li.pst:nth-child(3n)::after{top:35%;rotate:1deg;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 11 Q60 5 110 12 T198 8'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20' preserveAspectRatio='none'%3E%3Cfilter id='r' x='-5%25' y='-20%25' width='110%25' height='140%25'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='2' seed='3'/%3E%3CfeDisplacementMap in='SourceGraphic' scale='3.2'/%3E%3C/filter%3E%3Cg filter='url%28%23r%29' fill='none' stroke='%23000' stroke-width='5.5' stroke-linecap='round' stroke-linejoin='round' vector-effect='non-scaling-stroke'%3E%3Cpath d='M2 11 Q60 5 110 12 T198 8'/%3E%3C/g%3E%3C/svg%3E") 0 0/100% 100% no-repeat}.pad.kd li.pst{opacity:.8}.pad.kd li.pst:hover{opacity:1}
.pad .act{position:absolute;right:12px;bottom:10px;font-size:16px;background:var(--k);color:var(--w)}
.rw{position:absolute;left:0;height:56px;display:flex;align-items:center;gap:14px;color:var(--w);font:400 22px 'Archivo Black';cursor:pointer;box-sizing:border-box;padding:0 18px;transition:translate .20s cubic-bezier(.25,1.25,.4,1)}
.rw:hover{translate:-8px 0}
.rw .tt{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;position:relative;z-index:1}
.rw.sel{color:var(--HT);translate:-14px 0}.rw.sel::before{content:'';position:absolute;inset:0 -10px 0 -24px;background:var(--HOT);clip-path:polygon(3% 0,100% 6%,97% 100%,0 94%)}
.rw.dn{opacity:.55}.rw.dn .tt{text-decoration:line-through;text-decoration-thickness:3px}
.rw>*{position:relative}
.sk{all:unset;cursor:pointer;flex:none;font:400 19px 'Anton';letter-spacing:.03em;padding:3px 10px 4px;transform:rotate(-4deg);clip-path:polygon(0 8%,96% 0,100% 90%,4% 100%);z-index:1;position:relative}
.sk.n{background:var(--w);color:var(--k)}.sk.d{background:var(--i);color:var(--ON)}.sk.x{background:var(--ok);color:#0b0b0b}
.pl{flex:none;width:44px;text-align:center;font:400 40px 'Archivo Black';transform:skewX(-10deg)}
.pl.A{color:var(--bad)}.pl.B{color:var(--warn)}.pl.C{color:var(--p)}.pl.D{color:var(--m)}.rw.sel .pl{color:var(--HT)}
.tab{all:unset;cursor:pointer;position:absolute;font:400 25px 'Anton';color:var(--w);padding:4px 16px;letter-spacing:.02em;z-index:2}
.tab.on{color:var(--HT)}.tab.on::before{content:'';position:absolute;inset:0;background:var(--HOT);z-index:-1;clip-path:polygon(0 0,100% 0,92% 100%,0 100%);transform:skewX(-8deg)}
.scr{position:absolute;width:10px;background:var(--w);transform:rotate(-4deg);opacity:.9}.scr i{position:absolute;left:0;right:0;background:var(--k);outline:2px solid var(--w)}
.hint{position:absolute;display:flex;gap:10px;font:400 17px 'Archivo Black';color:var(--w)}.hint kbd{font:400 15px 'Archivo Black';background:var(--k);border:2px solid var(--w);padding:2px 8px;margin-right:6px}
.mt{position:absolute;left:34px;top:430px;width:336px;box-sizing:border-box;background:var(--k);border:3px solid var(--w);padding:12px 14px;transform:rotate(-3deg)}
.mt q{display:block;font:400 21px/1.15 'Archivo Black';quotes:none;color:var(--w)}.mt q b{background:var(--w);color:var(--k);padding:0 6px}
.mt .bar{width:190px;height:22px;border:3px solid var(--w);margin:10px 0 0;position:relative;background:var(--k)}.mt .bar i{position:absolute;left:0;top:0;bottom:0;background:var(--p);transition:width .3s}
.mt .pc{position:absolute;left:216px;top:36px;font:400 58px/1 'Anton';color:var(--p);transform:skewX(-8deg)}
.mt small{display:block;margin-top:12px;font:17px/1.25 DotGothic16;color:var(--w);opacity:.85}
.cf{position:absolute;left:0;width:430px;height:84px;cursor:pointer;transition:translate .20s cubic-bezier(.25,1.25,.4,1)}
.cf:hover{translate:8px 0}.cf .a{position:absolute;left:0;top:0;font:400 38px/1 'Anton';color:var(--w);transform:rotate(-2deg)}
.cf .b{position:absolute;left:0;right:0;top:40px;height:40px;background:var(--q);color:var(--BX);font:400 22px/40px 'Archivo Black';padding-left:26px;transform:skewX(-6deg);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cf .r{position:absolute;right:12px;top:-6px;font:400 62px/1 'Archivo Black';color:var(--w);transform:skewX(-8deg);z-index:2}.cf .r small{font:italic 400 17px 'Archivo Black';margin-right:4px}
.cf.sel .a{color:var(--HT);z-index:2;left:8px}.cf.sel .b{background:var(--p);color:var(--PT)}.cf.sel::before{content:'';position:absolute;left:-14px;right:-8px;top:0;height:80px;background:var(--HOT);clip-path:polygon(0 100%,3% 0,100% 8%,98% 96%)}
.cf.sel .r{color:var(--HT)}
.ht{position:absolute;display:flex;gap:3px}.ht button{all:unset;cursor:pointer;width:27px;height:26px;color:var(--k);transition:scale .24s,translate .24s}.ht button:hover{scale:1.7;translate:0 -3px;rotate:-15deg}.ht button.on{color:var(--HOT)}
.ds{position:absolute;box-sizing:border-box;background:var(--k);color:var(--w);border:3px solid var(--w);font:24px/1.3 DotGothic16;padding:14px 22px;transform:rotate(-2deg)}
.sl{position:absolute;white-space:nowrap;cursor:pointer;transition:translate .20s cubic-bezier(.25,1.25,.4,1)}
.sl b{display:inline-block;font:400 34px 'Archivo Black';background:var(--w);color:var(--k);padding:2px 12px 4px;transform:rotate(-3deg);clip-path:polygon(0 6%,100% 0,97% 100%,3% 94%)}
.sl i{display:inline-block;font:400 22px 'Anton';font-style:normal;background:var(--HOT);color:var(--HT);padding:2px 8px;margin-left:6px;transform:rotate(3deg)}
.sl small{display:block;font:20px DotGothic16;color:var(--w);margin:4px 0 0 8px}.sl:hover{translate:0 -3px}
.mn{display:block;position:absolute;cursor:pointer;text-decoration:none;transition:translate .20s cubic-bezier(.25,1.25,.4,1)}.mn:hover,.mn:focus-visible{translate:-12px 0;outline:0}.mn .l{transform-origin:50% 60%}.mn:hover .l,.mn:focus-visible .l{scale:1.2;translate:0 -4px}.mn:nth-of-type(even):hover .l,.mn:nth-of-type(even):focus-visible .l{rotate:-4deg}
.mn .ls{padding:2px 14px 2px 0}.mn::before{content:'';position:absolute;inset:-4px -20px -4px -30px;background:var(--p);clip-path:polygon(0 12%,100% 0,98% 100%,3% 90%);opacity:0;transition:opacity .20s;z-index:-1}.mn:hover::before,.mn:focus-visible::before{opacity:.95}
.mn:hover .l,.mn:focus-visible .l{filter:none}
.mdes{position:absolute;font:400 24px 'Archivo Black';color:var(--w);transform:rotate(-8deg);white-space:nowrap}
@media(prefers-reduced-motion:no-preference){.rw.ia,.cf.ia,.mn.ia{animation:rowin .26s calc(var(--n0)*45ms) cubic-bezier(.2,1,.3,1) backwards}}
@keyframes rowin{from{translate:90px 0;opacity:0}}
/* settings as a config screen */
.sh2{font:400 27px 'Archivo Black';transform:rotate(-2deg);padding-right:44px;flex:none;margin-bottom:22px}.sh2 small{font:15px DotGothic16;color:var(--p);margin-left:8px}
.set{overflow-x:hidden}
.f{padding:5px 12px;margin:0 -12px;position:relative;isolation:isolate;cursor:pointer}
.f{flex-wrap:wrap;justify-content:flex-end;column-gap:26px}.f>.fl{flex:none;display:flex;flex-wrap:nowrap}.fl .gap{display:inline-block;width:9px}.f textarea,.f input:not([type=checkbox]),.f select{flex:1 1 180px}
.set .l{translate:none!important;scale:none!important;rotate:none!important;animation:none!important}
@keyframes wg1{0%{clip-path:polygon(0 20%,100% 0,84% 100%,2% 80%)}25%{clip-path:polygon(4% 0,100% 26%,70% 100%,0 70%)}50%{clip-path:polygon(0 8%,92% 0,100% 82%,6% 100%)}75%{clip-path:polygon(2% 34%,100% 6%,78% 94%,0 100%)}100%{clip-path:polygon(0 20%,100% 0,84% 100%,2% 80%)}}
@keyframes wg2{0%{clip-path:polygon(0 12%,96% 0,78% 100%,3% 88%)}25%{clip-path:polygon(3% 0,100% 18%,86% 100%,0 76%)}50%{clip-path:polygon(0 24%,88% 0,100% 90%,5% 100%)}75%{clip-path:polygon(0 0,100% 14%,72% 100%,4% 82%)}100%{clip-path:polygon(0 12%,96% 0,78% 100%,3% 88%)}}
@keyframes wg3{0%{clip-path:polygon(0 38%,100% 30%,100% 44%,0 56%,0 70%,70% 62%,70% 74%,0 82%)}25%{clip-path:polygon(0 20%,86% 12%,100% 24%,0 40%,0 60%,100% 56%,100% 68%,0 78%)}50%{clip-path:polygon(0 44%,100% 36%,92% 50%,0 62%,0 20%,60% 12%,64% 24%,0 34%)}75%{clip-path:polygon(0 30%,78% 22%,100% 34%,0 50%,0 66%,100% 60%,90% 76%,0 88%)}}
.md button,.copy{position:relative;transition:translate .20s,background .20s}
/* every word is one tight chunk of cut-out letters with a heavy outline */
.fl{filter:drop-shadow(3px 0 0 var(--k)) drop-shadow(-3px 0 0 var(--k)) drop-shadow(0 3px 0 var(--k)) drop-shadow(0 -3px 0 var(--k))}
.fl .l{margin:0 -3px 0 0!important}.fl .gap{display:inline-block;width:14px}
.md button,.set .act.copy{all:unset;cursor:pointer;position:relative;isolation:isolate;padding:6px 8px;display:inline-flex;align-items:center;gap:4px;box-sizing:border-box}
.md button .jp{font:15px DotGothic16;color:var(--w)}
.set .copy{align-self:flex-start;margin-top:auto}


.th:hover{translate:0 -3px;box-shadow:4px 3px 0 var(--i)}
.f input[type=checkbox]{appearance:none;-webkit-appearance:none;order:2;margin:0 10px 0 0;width:190px;height:46px;box-sizing:border-box;cursor:pointer;position:relative;flex:none;overflow:visible;transform:rotate(-1deg);background:#0b0b0b;border:3px solid #fff;outline:0;--pc:polygon(11% 0,40% 3%,70% 0,95% 2%,98% 46%,97% 100%,65% 96%,35% 100%,8% 100%,13% 52%)}
.f input[type=checkbox]:checked{--pc:polygon(0 0,30% 3%,60% 0,80% 2%,84% 48%,81% 100%,55% 97%,25% 100%,0 100%,2% 50%)}
.f:hover input[type=checkbox]:not(:checked){--pc:polygon(60% 0,72% 3%,85% 0,100% 0,100% 50%,100% 100%,80% 97%,66% 100%,54% 100%,57% 50%)}
.f:hover input[type=checkbox]:checked{--pc:polygon(0 0,20% 3%,40% 0,50% 2%,55% 42%,57% 100%,40% 96%,20% 100%,0 100%,2% 50%)}
.f input[type=checkbox]::after{content:'';position:absolute;inset:-3px;z-index:0;background:#fff;clip-path:var(--pc);transition:clip-path .08s cubic-bezier(.2,1.6,.4,1)}
.f input[type=checkbox]::before{content:'OFF';position:absolute;z-index:2;right:-4px;top:-14px;font:400 66px/1 Anton,'Archivo Black';letter-spacing:-.02em;color:#0b0b0b;-webkit-text-stroke:11px #fff;paint-order:stroke fill;transform:rotate(-4deg);}
.f input[type=checkbox]:checked::before{content:'ON';left:-8px;right:auto;transform:rotate(3deg)}
.f input.flip::before{animation:grw .24s ease-out}.f input:checked.flip::before{transform-origin:18% 60%}.f input:not(:checked).flip::before{transform-origin:82% 60%}
@keyframes grw{0%{scale:.32;opacity:.6}55%{scale:1.22;opacity:1}78%{scale:.96}100%{scale:1}}
.f i.alt{display:block;order:3;flex:none;width:0;height:46px;margin:0;position:relative;pointer-events:none;z-index:3;transform:rotate(-1deg);opacity:0;transition:opacity .05s}
.f i.alt::after{position:absolute;top:0;text-align:center;font:400 33px/46px Anton,'Archivo Black';color:#f4f4f4;letter-spacing:.02em;transform:rotate(-7deg)}
.f input:checked+i.alt{margin:0 95px 0 -95px}.f input:checked+i.alt::after{content:'OFF';left:6px;width:76px}
.f input:not(:checked)+i.alt{margin:0 200px 0 -200px}.f input:not(:checked)+i.alt::after{content:'ON';left:12px;width:64px;transform:rotate(7deg)}
@keyframes tb{0%{translate:0 0;scale:1}35%{translate:0 -6px;scale:1.22}70%{translate:0 1px;scale:.95}100%{translate:0 0;scale:1}}.set .f:hover input[type=checkbox]::before,.set .opt:hover .pv i,.set .act.copy:hover .l{animation:tb .2s cubic-bezier(.3,1.5,.5,1)}.f:hover i.alt{opacity:1;transition-delay:0s}

.cd,.rw,.cf,.mn,.sl{transition:translate .3s cubic-bezier(.25,1.25,.4,1),scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1),background .2s,opacity .2s,color .2s}
/* Key Dates scroll: slim bar with an outline and a solid slab thumb, like the Persona menu scroll bar */
.pad.kd ul{max-height:292px;overflow-y:auto;overflow-x:hidden;padding:6px 14px 6px 16px;margin:8px -6px 0 -16px}
.pad.kd ul::-webkit-scrollbar{width:18px}
.pad.kd ul::-webkit-scrollbar-track{background:transparent;border:3px solid var(--k);margin:4px 0}
.pad.kd ul::-webkit-scrollbar-thumb{background:var(--k);border:3px solid var(--w);min-height:46px}
.pad.kd ul::-webkit-scrollbar-thumb:hover{background:var(--HOT)}
/* key date marker, legend, header hover, button hover */

.cd.ev.td::before{z-index:-1}
.pad.kd li[data-off]{cursor:pointer}
.cr{position:relative}.cr .dur{position:absolute;bottom:-5px;height:6px;background:var(--HOT);z-index:2;pointer-events:none;transform-origin:0 50%;animation:durin .4s cubic-bezier(.25,1.25,.4,1) backwards}@keyframes durin{from{scale:0 1}}.cd .ks.mid{opacity:0}.pad.kd li b s{display:block;text-decoration:none;font:400 15px/1 'Archivo Black';margin-top:-2px;opacity:.85}.pad.kd li.rg b{vertical-align:top}.pad.kd li.rg{margin-bottom:12px}.cd .ks{position:absolute;left:50%;bottom:-9px;margin-left:-10.5px;width:21px;height:21px;background:var(--HOT);clip-path:polygon(50% 0,62% 36%,100% 38%,70% 60%,80% 100%,50% 76%,20% 100%,30% 60%,0 38%,38% 36%);z-index:3;transition:scale .3s cubic-bezier(.25,1.25,.4,1)}.cd:hover .ks{scale:1.7}
.pad.kd li .kh{display:inline-block;vertical-align:middle;width:19px;height:19px;margin:0 10px 4px 10px;background:var(--HOT);clip-path:polygon(50% 0,62% 36%,100% 38%,70% 60%,80% 100%,50% 76%,20% 100%,30% 60%,0 38%,38% 36%)}.pad.kd li:hover .kh{background:var(--HT)}
.sb{position:fixed;z-index:99;pointer-events:none;left:0;top:0;opacity:0;scale:calc(.5*var(--bs,1));rotate:4deg;transform-origin:var(--tx,50%) 0;filter:drop-shadow(2.5px 0 0 var(--w)) drop-shadow(-2.5px 0 0 var(--w)) drop-shadow(0 2.5px 0 var(--w)) drop-shadow(0 -2.5px 0 var(--w));transition:opacity .12s,scale .28s cubic-bezier(.25,1.45,.4,1),rotate .28s cubic-bezier(.25,1.45,.4,1)}.sb.on{opacity:1;scale:var(--bs,1);rotate:-3deg}
.sb div{background:var(--k);color:var(--w);padding:40px 30px 13px 18px;font:400 22px/1.1 'Archivo Black';font-style:italic;white-space:nowrap;transition:clip-path .11s linear}
.s{user-select:none;-webkit-user-select:none}textarea,input{user-select:text;-webkit-user-select:text}.pad.kd .kl{position:absolute;left:22px;bottom:14px;font:400 17px 'Special Elite',monospace;display:flex;align-items:center;gap:10px}.pad.kd .kl span{display:block;white-space:pre;opacity:.9}.pad.kd .kl span b{display:inline-block;font-weight:400;padding:2px 3px;transition:scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1)}.pad.kd .kl span b:hover{scale:1.28;rotate:-6deg}.pad.kd .kl i{transition:scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1)}.pad.kd .kl i:hover{scale:1.7;rotate:25deg}
.pad.kd .kl i{flex:none;width:19px;height:19px;background:var(--HOT);clip-path:polygon(50% 0,62% 36%,100% 38%,70% 60%,80% 100%,50% 76%,20% 100%,30% 60%,0 38%,38% 36%)}
.pad.kd h4{display:inline-block;cursor:default;transform-origin:0 70%;transition:scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1)}
.pad.kd h4{display:inline-block;cursor:default;rotate:-1.5deg;transform-origin:0 70%;transition:scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1)}.pad.kd h4:hover{scale:1.05;rotate:1deg}.pad.kd h4 span{display:inline-block}
.mini{transition:translate .3s cubic-bezier(.25,1.25,.4,1),scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1),background .2s}
.mini:hover,.mini:not(.ghost):hover{scale:1.28;rotate:-7deg}
.mini.tdy:hover{rotate:-4deg;scale:1.2}
.md button:hover,.set .copy:hover{scale:1.06;rotate:-2deg}
.th:hover{scale:1.25;rotate:6deg}
/* scale always comes with a little rotation */
.fr .l,.fr .ab.tag,.wm,.pad.kd li,.act,.ht button{transition:translate .3s cubic-bezier(.25,1.25,.4,1),scale .3s cubic-bezier(.25,1.25,.4,1),rotate .3s cubic-bezier(.25,1.25,.4,1),background .2s,color .2s,opacity .2s}
.mn{transition:translate .20s ease-out}
/* header hover: the icon wiggles, the .exe box floats, spikes breathe, dots drift */
.pop,.dt,.dt2{transform-box:fill-box;transform-origin:50% 50%}
@media(prefers-reduced-motion:no-preference){
.s:hover .pop.ic,.s:focus-within .pop.ic{animation:wob .7s ease-in-out infinite}
.pop:not(.ic){animation:eight 6s linear infinite}
.s:hover .pop:not(.ic),.s:focus-within .pop:not(.ic){animation:eightb 2.6s linear infinite}
.s:hover .sh,.s:focus-within .sh{animation:spk .45s ease-in-out infinite alternate}
.s:hover .dt,.s:focus-within .dt{animation:drift 1.4s ease-in-out infinite}
.s:hover .dt2,.s:focus-within .dt2{animation:drift 1.1s ease-in-out infinite reverse}}
@keyframes wob{0%,100%{rotate:-5deg;scale:1.04}25%{rotate:6deg;scale:1.1}50%{rotate:-7deg;scale:1.04}75%{rotate:5deg;scale:1.09}}
@keyframes eight{0%,100%{translate:0 0;rotate:0deg}12.5%{translate:3.5px -3.5px;rotate:.6deg}25%{translate:5px 0;rotate:0deg}37.5%{translate:3.5px 3.5px;rotate:-.6deg}50%{translate:0 0;rotate:0deg}62.5%{translate:-3.5px -3.5px;rotate:.6deg}75%{translate:-5px 0;rotate:0deg}87.5%{translate:-3.5px 3.5px;rotate:-.6deg}}
@keyframes eightb{0%,100%{translate:0 0;rotate:0deg}12.5%{translate:7px -7px;rotate:1.5deg}25%{translate:10px 0;rotate:0deg}37.5%{translate:7px 7px;rotate:-1.5deg}50%{translate:0 0;rotate:0deg}62.5%{translate:-7px -7px;rotate:1.5deg}75%{translate:-10px 0;rotate:0deg}87.5%{translate:-7px 7px;rotate:-1.5deg}}
@keyframes spk{from{transform:scale(1.02,1)}to{transform:scale(1.09,1.04)}}
@keyframes drift{0%,100%{translate:0 0}50%{translate:-7px -6px}}
/* settings text: plain heavy serif like the Persona menu; hover is one slab of the theme colour that shears in */
.f>.fl,.md button .fl,.copy .fl{position:relative}
.fl{filter:none!important}
.set .fl,.set .md button,.set .act.copy,.set .f{font-family:'Alegreya',serif;font-weight:800;letter-spacing:.045em;color:var(--w)}.set .act.copy{font-size:21px;width:max-content;text-shadow:0 2px 0 var(--k)}
.set .fl{font-size:21px;text-shadow:0 2px 0 var(--k)}
.set .md button .jp{font-family:DotGothic16}
.day .set>.shat,[data-day='1'] .set>.shat{opacity:.22}.set{align-items:flex-end}.set .f{align-self:flex-end;justify-content:flex-end}.set .md{justify-content:flex-end}.set .ths{justify-content:flex-end;padding-right:0}.set .sh2{padding-right:0;align-self:flex-end}.set .f textarea,.set .f input:not([type=checkbox]),.set .f select{flex:0 1 300px!important}


.set .md{display:none}.set .gap{height:8px;flex:none}
.set .f.opt{display:flex;align-items:center;gap:18px;flex-wrap:nowrap}.set .opt .fl{font-size:21px;font-style:normal;white-space:nowrap}
.pk{order:2;position:relative;width:190px;height:52px;box-sizing:border-box;cursor:pointer;transform:rotate(-1deg);-webkit-tap-highlight-color:transparent}
.pk .pv{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#fff;clip-path:polygon(0 6%,6% 0,50% 4%,96% 0,100% 8%,98% 94%,100% 100%,50% 96%,4% 100%,0 92%);font:400 38px/1 Anton,'Archivo Black';letter-spacing:.02em;color:#0b0b0b}
.pk .pv{isolation:isolate}.pk .pv::before{content:'';position:absolute;inset:7px 6px;background:#0b0b0b;z-index:-2}.pk .pv::after{content:'';position:absolute;inset:9px 20px;background:#fff;rotate:-2.5deg;z-index:-1}.opt:hover .pk .pv::before{background:#fff}
.pk .pv.flip{animation:grw .22s ease-out}
.pk .pa{all:unset;position:absolute;top:50%;margin-top:-12px;width:34px;height:24px;background:#fff;pointer-events:none;opacity:0}
.pk .pa{z-index:2}.pk .pa:first-child{left:4px;clip-path:polygon(100% 0,0 50%,100% 100%)}.pk .pa:last-child{right:4px;clip-path:polygon(0 0,100% 50%,0 100%)}
.pk .pa::after{content:'';position:absolute;top:0;bottom:0;width:100%;background:#0b0b0b}.pk .pa:first-child::after{right:0;clip-path:polygon(100% 0,18% 50%,100% 100%,84% 50%)}.pk .pa:last-child::after{left:0;clip-path:polygon(0 0,82% 50%,0 100%,16% 50%)}
.opt:hover .pk .pa{opacity:1}.opt:hover .pk .pa:first-child{animation:pal 1.3s linear infinite}.opt:hover .pk .pa:last-child{animation:par 1.3s linear infinite}
.pk .pa.end,.opt:hover .pk .pa.end{opacity:0}
@keyframes pal{from{translate:0 0}to{translate:-11px 0}}
@keyframes par{from{translate:0 0}to{translate:11px 0}}
.set>.shat{position:absolute;left:0;top:0;width:100%;height:100%;z-index:-1;pointer-events:none}.set{isolation:isolate}
.set .sh2{font-size:46px;line-height:1;margin-bottom:26px;padding:0 0 12px;transform:rotate(-2deg);background:linear-gradient(var(--i),var(--i)) left bottom/min(100%,330px) 7px no-repeat,linear-gradient(var(--k),var(--k)) 14px calc(100% - 3px)/min(100%,330px) 7px no-repeat}
.set .sh2 .fl{font-size:46px;letter-spacing:.09em;text-shadow:4px 4px 0 var(--k)}.set .sh2 small{font-size:19px;margin-left:12px}
.set .ths{gap:14px;margin-bottom:10px}.set .th{width:38px;height:34px;border:3px solid var(--k);box-shadow:3px 3px 0 var(--k)}
.set .th[aria-pressed=true]{outline:0;translate:0 -4px;scale:1.14;box-shadow:0 0 0 3px var(--w),5px 6px 0 var(--k)}
.set .md button,.set .act.copy{background:color-mix(in srgb,var(--w) 9%,var(--k));border:3px solid var(--w);padding:6px 16px;clip-path:polygon(0 8%,4% 0,96% 4%,100% 0,98% 92%,100% 100%,3% 96%,0 100%)}
.set .md button,.set .act.copy{width:140px!important;height:46px;justify-content:center;white-space:nowrap}.set .md button[aria-pressed=true]{border-color:var(--i)}
.set .md button:hover,.set .act.copy:hover{border-color:var(--i)}
.set .sh2{transition:scale .15s cubic-bezier(.2,1.6,.4,1),rotate .15s;transform-origin:right bottom;cursor:default}.set .sh2:hover{scale:1.06;rotate:2deg;translate:0 -6px}
.set .md{gap:18px}
.f textarea,.f input:not([type=checkbox]),.f select{background:#0b0b0b!important;color:#f2f2f2!important;border:0;border-left:9px solid var(--i);clip-path:polygon(0 0,100% 4%,99% 100%,1.5% 96%);padding-left:12px;box-shadow:none}
.f textarea::placeholder,.f input::placeholder{color:#8d8da0}
.f textarea:focus,.f input:focus,.f select:focus{outline:0;border-left-color:var(--HOT)}
.set .f:hover .fl,.set .f:focus-within .fl,.set .md button:hover .fl,.set .md button:hover .jp,.set .md button[aria-pressed=true] .fl,.set .md button[aria-pressed=true] .jp,.set .act.copy:hover,.set .act.copy:hover .fl{color:#fff!important;text-shadow:none}
.f::before,.f::after,.md button::before,.md button::after,.copy::before,.copy::after{content:'';position:absolute;z-index:-1;opacity:0;pointer-events:none}
.f::before{z-index:-2;inset:-1px -30px -1px 0;background:var(--i)}.f::after{display:none}
.md button::before,.copy::before{z-index:-2;inset:-2px -10px -2px 0;background:var(--i)}.md button::after,.copy::after{display:none}
.f:hover::before,.f:hover::after,.f:focus-within::before,.f:focus-within::after,.md button:hover::before,.md button:hover::after,.copy:hover::before,.copy:hover::after{opacity:1}
.f:hover::before,.f:focus-within::before,.md button:hover::before,.copy:hover::before{clip-path:polygon(var(--c0,0 20%),var(--c1,100% 0),var(--c2,84% 100%),var(--c3,2% 80%));transition:clip-path .15s linear}
.f:hover::after,.f:focus-within::after,.md button:hover::after,.copy:hover::after{clip-path:polygon(var(--d0,0 12%),var(--d1,96% 0),var(--d2,78% 100%),var(--d3,3% 88%));transition:clip-path .15s linear}
.f:hover .l,.f:focus-within .l,.md button:hover .l,.copy:hover .l{color:var(--p)!important}
.f:hover .l:nth-child(3n+2),.f:focus-within .l:nth-child(3n+2),.md button:hover .l:nth-child(3n+2),.copy:hover .l:nth-child(3n+2){background:var(--p)!important;color:var(--k)!important}
@media(prefers-reduced-motion:no-preference){
.f:hover::before,.f:focus-within::before,.md button:hover::before,.copy:hover::before{animation:none}
.f:hover::after,.f:focus-within::after,.md button:hover::after,.copy:hover::after{animation:none}
}
@keyframes top1{0%{z-index:-1}50%{z-index:-2}}
@keyframes top2{0%{z-index:-2}50%{z-index:-1}}
@keyframes ink{0%{color:var(--p)}50%{color:var(--i)}}
@keyframes inkb{0%{background:var(--p);color:var(--k)}50%{background:var(--i);color:var(--k)}}
.md button[aria-pressed=true] .l{color:var(--w)!important;outline:0}
.md button[aria-pressed=true] .l:nth-child(3n+2){background:var(--w)!important;color:var(--k)!important}
.md button[aria-pressed=true]::before{opacity:1;clip-path:polygon(0 20%,100% 0,84% 100%,2% 80%)}
.vws{display:flex;gap:14px;flex-basis:100%;margin:2px 0 6px}.vt{all:unset;cursor:pointer;font-family:"Archivo Black";font-size:16px;padding:9px 20px 10px;background:#ff8fc4;color:#17131f;box-shadow:4px 4px 0 #000;border:2px solid #000;transform:skewX(-8deg);transition:scale .15s cubic-bezier(.25,1.6,.4,1),rotate .15s cubic-bezier(.25,1.6,.4,1)}.vt:hover{scale:1.1;rotate:-3deg}.vt[aria-pressed=true]{outline:3px solid #fff;outline-offset:3px}.vt:focus-visible{outline:3px dashed #fff;outline-offset:3px}body.day .vt[aria-pressed=true]{outline-color:#17131f}
.pgv{border:3px solid currentColor;padding:18px 18px 26px;position:relative}.pgv[hidden],.tiles[hidden]{display:none}.pgv .pgh{display:flex;flex-wrap:wrap;gap:6px 20px;align-items:baseline;margin:0 0 16px}.pgv .pgh b{font:400 22px "Archivo Black"}.pgv .pgh span{font-size:15px;opacity:.8}.pgv .pgh em{font-style:normal;font-size:15px;flex-basis:100%;opacity:.8}
.fg .fc{display:flex;gap:10px;align-items:center;justify-content:space-between}.ptm{margin-top:10px;font-size:15px}.ptm b{font:400 15px 'Archivo Black'}.ptm .k[aria-pressed=false]{background:#17131f;color:#fff;border-color:#fff}.fg.off .ptm .k{background:#ff8fc4;color:#17131f;border-color:#000}.fg .kb{display:flex;gap:8px;flex:none}.kc{all:unset;cursor:pointer;font:400 13px "Archivo Black";padding:5px 12px 6px;background:#ff8fc4;color:#17131f;box-shadow:3px 3px 0 #000;border:2px solid #000;transform:skewX(-8deg);transition:scale .15s cubic-bezier(.25,1.6,.4,1),rotate .15s cubic-bezier(.25,1.6,.4,1)}.kc:hover{scale:1.15;rotate:-4deg}.kc:focus-visible{outline:3px dashed currentColor;outline-offset:2px}.fg.off .kc.k{background:#17131f;color:#fff;border-color:#fff}.fg.off .t{opacity:.32;filter:grayscale(1);outline:3px dashed currentColor;outline-offset:-3px}.fg .t{transition:opacity .2s}
.dts{display:flex;gap:1px;pointer-events:none;transform-origin:100% 50%}.dts i{flex:none;display:block;width:12px;height:12px;border-radius:50%;background:#bdbdc9;border:1px solid var(--k);box-shadow:1px 1px 0 var(--k)}.dts i.v{background:#fff;scale:1.2}.dts i.c{background:var(--CUR)}.dts i.v.c{box-shadow:0 0 0 1px #fff,1px 1px 0 1px var(--k)}
.pcl{display:flex;flex-direction:column;gap:18px;min-width:0;align-self:stretch}.pgp{margin:0;flex:1 0 74px;display:grid;place-items:center;padding:12px;font-size:17px;text-align:center;background:color-mix(in srgb,currentColor 9%,transparent)}@media(max-width:760px){.pcl{grid-column:1/-1!important}}.tiles{display:grid;grid-template-columns:repeat(12,1fr);gap:18px;align-items:start}
.t{min-width:0}@media(max-width:760px){.fg{grid-column:1/-1!important}}
@@CSS2@@
</style></head><body><script>
const TZ='Australia/Melbourne',P=new URLSearchParams(location.search),DAY=864e5;
const fmt=(o,d=new Date())=>new Intl.DateTimeFormat('en-AU',{timeZone:TZ,...o}).format(d);
const iso=()=>new Intl.DateTimeFormat('en-CA',{timeZone:TZ,year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
const num=s=>Date.parse(s+'T00:00:00Z'),today=()=>num(P.get('today')||iso())||num(iso());
const show=(n,o)=>new Intl.DateTimeFormat('en-AU',{timeZone:'UTC',...o}).format(new Date(n));
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const KJ='日月火水木金土';

/* ink, paper, main, accent, deep, pale */
const mix=(a,b,t)=>'#'+[1,3,5].map(j=>Math.round(parseInt(a.slice(j,j+2),16)*(1-t)+parseInt(b.slice(j,j+2),16)*t).toString(16).padStart(2,'0')).join('');
const ink=(k,w,i,p,d,q)=>({k,w,i,p,d,q,g:mix(q,i,.18),m:mix(i,p,.5),n:mix(i,p,.3)});
/* night: black slabs, white letters. day: the same colours with black and white swapped. */
const night=(a,o)=>{const v=ink(...a.split(' ').map(x=>'#'+x));return{...v,hi:'#fff',ON:v.w,PT:v.d,DT:v.d,BX:v.k,BR:v.w,TK:v.k,TB:v.w,AC:v.p,HOT:v.i,HT:v.w,NW:v.w,NT:v.k,EV:v.w,ET:v.k,LH:v.p,LT:v.d,CUR:v.i,CT:v.w,...o}};
const day=(a,o)=>{const v=ink(...a.split(' ').map(x=>'#'+x));return{...v,hi:v.k,ON:'#ffffff',PT:v.w,DT:mix(v.p,'#ffffff',.35),BX:v.w,BR:v.i,TK:'#ffffff',TB:v.i,AC:v.i,HOT:v.i,HT:'#ffffff',NW:v.w,NT:v.k,EV:v.w,ET:v.k,LH:v.p,LT:v.w,CUR:v.i,CT:'#ffffff',...o}};
/* Violet Sakura (was Sakura Electric) is purple, black and white. Pink is a spotlight: today, this week, the next event, one letter. */
const PINK='#ff9ccb',PI='#1f0d4a',SPOT={HOT:PINK,HT:PI,NW:PINK,NT:PI,EV:PINK,ET:PI,LH:PINK,LT:PI,spot:PINK,CUR:PINK,CT:PI};
const TH={
 sakura:['Violet Sakura',night('0e0816 f6f0ff 5b2fc9 b79cf5 1f0d4a e2d9fa',SPOT),day('faf7ff 140f1e 5b2fc9 9a7bee d6c9f6 ece6fa',SPOT)],
 purple:['Blue 3',night('040a1c f2f8ff 1466ff 6fc3ff 08205f d9eaff',{CUR:'#6fc3ff',CT:'#08205f'}),day('f5faff 07101f 1466ff 4fa8ff c4dcff e4f0ff',{CUR:'#6fc3ff',CT:'#08205f'})],
 red:['Red 5',night('050505 ffffff e60012 e60012 121212 ffffff',{PT:'#ffffff',DT:'#c4000f',m:'#a3000d',CUR:'#050505',CT:'#ffffff',WK:'#ffb3ba',CX:'#050505'}),day('ffffff 0a0a0a e60012 e60012 f4eded f7f3f3',{PT:'#ffffff',m:'#a3000d',DT:'#ff7d7d',CUR:'#050505',CT:'#ffffff'})],
 vapor:['Vapor Ice',night('0f0a14 f6faff d0207e 8fd6ff 3d0f3d e4f3fe'),day('fafdff 140c18 d0207e 8fd6ff cdeafd e6f5fe')],
 mint:['Ultramint',night('0c0a14 f3fffa 6a35d9 9ff0d0 24105e e3f8f0'),day('f9fffc 100c1a 6a35d9 8fe8c6 c9f3e2 e6f8f0')]};
for(const k in TH)for(const j of[1,2]){const v=TH[k][j],a={sakura:[PINK,PI],purple:['#6fc3ff','#08205f'],red:['#050505','#ffffff'],vapor:['#8fd6ff','#3d0f3d'],mint:['#9ff0d0','#24105e']}[k];v.YH=a[0];v.YT=a[1];v.SH=k==='red'?v.w:v.p;v.YP=k==='red'&&j===2?'#ffffff':v.YH;v.YQ=k==='red'&&j===2?'#050505':v.YT;if(k==='red')v.NS='#e60012'}
const swatch=t=>`--a:${t[1].i};--b:${t[0]==='Red 5'?'#000':t[1].spot||t[1].p}`;

@@DATES@@@@QUOTES@@
/* seeded, so the artwork is identical on every load */
let sd=1;const R=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*(sd/2147483647)};
@@IC@@@@SHARDS@@@@DOTS@@
const bars=(x,y,h,n,c='var(--w)')=>{let s='',q=x;for(let k=0;k<n;k++){const w=[2,5,3,8,2,4][k%6];s+=`<rect x="${q}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`;q+=w+[3,3,6,2,4][k%5]}return s};
const grid=c=>{let s='';for(let k=0;k<12;k++)s+=`<path d="M${k*44-60} 290L${k*30+60} 0M0 ${k*28}L440 ${k*28-46}" stroke="${c}"/>`;return s};
const T=(x,y,z,c,t,f='DotGothic16')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${c}" font-family="${f}">${t}</text>`;
const F={A:['Anton',1.12,0],B:['Archivo Black',1,0],T:['Special Elite',1.22,6],D:['Dela Gothic One',.94,0],M:['Rubik Mono One',.88,0],P:['DotGothic16',1.2,0]};
const LOOK={w:['','--w'],W:['--w','--k'],i:['--i','--ON'],p:['--p','--PT'],h:['--LH','--LT'],n:['','--p']};
const KDH='K<span>e</span>y <span>D</span>ate<span>s</span>';
const AUTO=[['A','w',-5,1.12],['T','p',5,1.15],['B','w',-3,1],['D','i',5,.95],['A','w',-4,1.12],['T','W',4,1.12],['M','w',-5,.92],['A','w',5,1.12],['D','p',-5,1],['B','w',4,1.02],['T','i',-4,1.1],['A','W',5,1.05]];
const pt=(t)=>String(t);
const FP=(()=>{const z=@@FUTP@@;for(let i=1;i<z.D.length;i++)for(let k=0;k<z.D[i].length;k++)z.D[i][k]+=z.D[i-1][k];return z})();
const PKU=r=>{const i=['auto','day','night'].indexOf(mode());r.querySelector('.pk').querySelectorAll('.pa').forEach(b=>b.classList.toggle('end',(+b.dataset.s<0&&i===0)||(+b.dataset.s>0&&i===2)))};
const RGN={day:'LiGhT',night:'DaRK',auto:'AuTo'};
const RG=m=>[...RGN[m]].map((c,i)=>{const r=[-7,5,-4,7,-6][i%5],y=[0,-3,3,-2,2][i%5],z=c===c.toLowerCase()?.93:[1.08,1,1.12,1,1.06][i%5];return `<i style="display:inline-block;font-style:normal;transform:translateY(${y}px) rotate(${r}deg) scale(${z});margin:0 1px">${c.toUpperCase()}</i>`}).join('');
const autoRec=(t,s)=>[...t].map((c,j)=>c===':'||c==='-'?['B','n',0,.8]:AUTO[(j+s)%AUTO.length]);
function letters(txt,rec,px,seed=7,cur=0){return [...txt].map((c,j)=>{
 if(c===' ')return'<span class="gap"></span>';sd=seed*97+j*131+1;R();
 const[f,lk,rot,sz]=rec[j]||AUTO[j%12],[fam,k,dy]=F[f],[bg,fg]=cur?(LOOK[lk][0]?['--CUR','--CT']:['','--CUR']):LOOK[lk],s=px*k*sz,q=()=>R(0,9).toFixed(1);
 const clip=bg?`background:var(${bg});clip-path:polygon(${q()}% ${q()}%,${100-q()}% ${q()}%,${100-q()}% ${100-q()}%,${q()}% ${100-q()}%);padding:${px*.13}px ${px*.12}px ${px*.1}px;margin:0 2px;z-index:2`:'padding:0 2px';
 return`<span class="l" style="--n0:${j};--r:${rot}deg;--dy:${dy}px;font:400 ${s}px '${fam}';color:var(${fg});transform:rotate(${rot}deg) translateY(${dy}px);${clip}">${esc(c)}</span>`}).join('')}
const slabs=(poly,dx=-5,dy=-6)=>`<g class="slab"><polygon class="ed" points="${poly}" fill="var(--w)" transform="translate(${dx} ${dy})"/><polygon points="${poly}" fill="var(--k)"/></g>`;
let uid=0;
/* shrink a line until it fits its slot. A hidden line measures 0: keep the size it had, it is measured again when it shows */
function fit(el){if(!el||!el.scrollWidth&&el.style.transform.includes('scale'))return;const m=+el.dataset.m,k=Math.min(+(el.dataset.x||1),m/el.scrollWidth);el.style.transform=`rotate(${el.dataset.r||0}deg) scale(${k})`}
const ab=(x,y,m,html,st='',r=0,cls='')=>`<div class="ab ${cls}" data-m="${m}" data-r="${r}" style="left:${x}px;top:${y}px;${st}">${html}</div>`;

const WX={
 sun:'<path d="M50 0l9 20 20-9-5 22 24 4-18 16 14 19-23-1 0 24-19-15-18 16-3-24-24 2 13-20L0 40l23-6-6-23 21 9z" fill="var(--i)" stroke="var(--w)" stroke-width="7"/>',
 cloud:'<path d="M12 84L0 64l13-16 15 1 6-23 28-5 15 20 22-3 14 21-10 26z" fill="var(--k)" stroke="var(--w)" stroke-width="7"/>',
 part:'<path d="M66 0l8 14 16-6-2 17 17 5-13 11 9 15-17 1-3 17-13-11-14 10-3-17-17-1 9-15-13-11 17-5-2-17 16 6z" fill="var(--i)" stroke="var(--w)" stroke-width="6"/><path d="M12 92L0 74l12-16 14 1 6-21 26-5 14 18 20-3 13 20-9 24z" fill="var(--k)" stroke="var(--w)" stroke-width="7"/>',
 rain:'<path d="M12 60L0 42l13-16 15 1 6-19 28-5 15 18 22-3 14 19-10 23z" fill="var(--k)" stroke="var(--w)" stroke-width="7"/><path d="M26 72l14 0-14 40-14 0zM56 72l14 0-14 40-14 0zM86 72l14 0-14 40-14 0z" fill="var(--i)" stroke="var(--w)" stroke-width="3"/>',
 storm:'<path d="M12 60L0 42l13-16 15 1 6-19 28-5 15 18 22-3 14 19-10 23z" fill="var(--k)" stroke="var(--w)" stroke-width="7"/><path d="M62 48L32 84l18-3-10 34 38-46-19 3 14-24z" fill="var(--i)" stroke="var(--w)" stroke-width="5"/>',
 fog:'<path d="M4 18l92-6-3 15-92 6zM16 48l92-6-3 15-92 6zM0 78l92-6-3 15-92 6z" fill="var(--k)" stroke="var(--w)" stroke-width="5"/>'};
function sky(c){if(c===0)return['sun','晴れ'];if(c<=2)return['part','晴れ時々曇り'];if(c===3)return['cloud','曇り'];if(c<=48)return['fog','霧'];if(c<=57)return['rain','小雨'];if(c<=67||(c>=80&&c<=82))return['rain','雨'];if(c<=86)return['cloud','雪'];return['storm','雷雨']}

const rClock=[['A','w',-5,1.12],['B','i',4,.95],['T','W',-5,1.05]];
function timeRec(t){let j=0;return[...t].map(c=>c===':'?['B','n',0,.8]:[['A','w',-5,1.12],['D','i',4,.86],['T','W',-5,1.05],['A','w',4,1.1]][(j++ + (t.length>4?3:0))%4])}

/* quotes.txt and events.txt sit next to this page. One per line:  Quote | Author   and   2027-02-22 O Week */
const files={},text=n=>files[n]||(files[n]=fetch(n,{cache:'no-cache'}).then(r=>r.ok?r.text():'').catch(()=>''));
const parseQ=t=>t.split(/\r?\n/).map(l=>l.trim()).filter(l=>l&&l[0]!=='#').map(l=>{const i=l.lastIndexOf('|');return i<0?[l,'']:[l.slice(0,i).trim(),l.slice(i+1).trim()]}).filter(q=>q[0]);
const parseE=t=>{const D='(\\d{4}-\\d\\d-\\d\\d)',R=new RegExp('^'+D+'(?:\\s*(?:->|→|to|until|\\.\\.|–|—|-|~)\\s*'+D+')?[\\s|,:-]*(.+)$','i');return t.split(/\r?\n/).map(l=>l.trim().match(R)).filter(m=>m&&!isNaN(num(m[1]))).map(m=>{const t0=num(m[1]),e0=m[2]?num(m[2]):0;return{t:t0,e:e0>t0?e0:0,n:m[3].trim()}}).sort((a,b)=>a.t-b.t)};
const EVENTS='2027-02-22 to 2027-02-26 O Week\n2027-03-01 Semester 1\n2027-03-29 to 2027-04-02 Mid-sem break\n2027-05-28 Classes end\n2027-05-31 to 2027-06-04 SWOTVAC\n2027-06-07 to 2027-06-25 Exams\n2027-07-19 to 2027-07-23 O Week\n2027-07-26 Semester 2\n2027-09-20 to 2027-09-24 Mid-sem break\n2027-10-22 Classes end\n2027-10-25 to 2027-10-29 SWOTVAC\n2027-11-01 to 2027-11-19 Exams';
/* tasks.txt:  Title | A | doing   (A to D for priority, then new / doing / done) */
const parseT=t=>t.split(/\r?\n/).map(l=>l.trim()).filter(l=>l&&l[0]!=='#').map(l=>{const [n,p,s]=l.split('|').map(x=>x.trim());return{n,p:/^[A-D]$/i.test(p||'')?p.toUpperCase():'C',s:/^do(ne|ing)|^on/i.test(s||'')?(/^done/i.test(s)?'x':'d'):'n'}}).filter(x=>x.n);
const TASKS='Sort out O Week timetable | A | doing\nBuy a lab notebook | C | new\nWatch ENG1005 week 1 lecture | B | new\nJoin the Wired Discord | D | done';
const parseU=t=>t.split(/\r?\n/).map(l=>l.trim()).filter(l=>l&&l[0]!=='#').map(l=>{const a=l.split('|').map(x=>x.trim());return{c:a[0],n:a[1]||a[0],d:+a[2]||0,t:a[3]||''}}).filter(x=>x.c);
const UNITS='ENG1005 | Engineering mathematics | 0 | Name your other units in the cog, one per line';
const parseS=t=>t.split(/\r?\n/).map(l=>l.trim()).filter(l=>l&&l[0]!=='#').map(l=>{const a=l.split('|').map(x=>x.trim());return{n:a[0],v:+a[1]||0}}).filter(x=>x.n).slice(0,8);
const SKILLS='Maths | 3\nPhysics | 3\nCoding | 4\nElectronics | 1\nFitness | 2';
const parseM=t=>t.split(/\r?\n/).map(l=>l.trim()).filter(l=>l&&l[0]!=='#').map(l=>{const a=l.split('|').map(x=>x.trim());let u=a[1]||'#';if(/^[\w-]+(\.[\w-]+)+(\/|$)/.test(u))u='https://'+u;if(!/^(https?:|notion:|mailto:|#)/i.test(u))u='#';return{n:a[0],u,d:a[2]||''}}).filter(x=>x.n).slice(0,8);
const MENU='Moodle | https://learning.monash.edu | Unit pages and quizzes\nMonash | https://my.monash.edu | Student portal, your home page\nTimetable | https://my-timetable.monash.edu/'+(new Date().getFullYear()%2?'odd':'even')+'/student | Allocate+, pick your classes\nEmail | https://mail.google.com/a/monash.edu | Student email\nEd | https://edstem.org/au/dashboard | Unit forums\nLibrary | https://www.monash.edu/library | Search, and book a room\nHandbook | https://handbook.monash.edu | Units and course maps\nYouTube | https://www.youtube.com | Lectures, honest';
const rays=(cx,cy,n,c,id,cp='0,0 300,0 190,620 0,620')=>`<clipPath id="${id}"><polygon points="${cp}"/></clipPath><g clip-path="url(#${id})">${Array.from({length:n},(_,k)=>{const a=k*2*Math.PI/n,b=a+Math.PI/n;return`<polygon points="${cx},${cy} ${cx+900*Math.sin(a)},${cy-900*Math.cos(a)} ${cx+900*Math.sin(b)},${cy-900*Math.cos(b)}" fill="${c}"/>`}).join('')}</g>`;
const WIN=(sel,n,k)=>Math.max(0,Math.min(sel-Math.floor(k/2),n-k));

const HEART='<svg viewBox="0 0 24 22" width="27" height="26" fill="currentColor"><path d="M12 21C-6 8 4-3 12 5c8-8 18 3 0 16z"/></svg>';
const keys=(el,f)=>document.addEventListener('keydown',e=>{if(!(el.matches(':hover')||el.contains(document.activeElement))||/TEXTAREA|INPUT|SELECT/.test(e.target.tagName))return;f(e)});
const listNav=(el,st,re,q)=>{keys(el,e=>{const n=st.L?st.L.length:0,d=e.key==='ArrowDown'?1:e.key==='ArrowUp'?-1:0;if(d){e.preventDefault();st.sel=Math.max(0,Math.min(n-1,(st.sel||0)+d));re()}else if(q)q(e)});el.addEventListener('wheel',e=>{if(!st.L||st.L.length<7)return;e.preventDefault();st.sel=Math.max(0,Math.min(st.L.length-1,(st.sel||0)+(e.deltaY>0?1:-1)));re()},{passive:false})};
/* the day in named parts, instead of numbers */
const PARTS=[[0,'MIDNIGHT','真夜中','hour','d'],[5,'EARLY MORNING','早朝','dawn','p'],[8,'MORNING','朝','sun','q'],[11,'LUNCHTIME','昼休み','bento','p'],[14,'AFTERNOON','午後','sun2','q'],[18,'AFTER SCHOOL','放課後','train','p'],[20,'EVENING','夜','eve','i'],[23,'LATE NIGHT','深夜','moon','d']];
const part=h=>[...PARTS].reverse().find(p=>h>=p[0])||PARTS[0];
const hills='<polygon points="-400,290 -400,232 40,214 96,190 160,222 236,176 300,214 372,184 440,206 840,220 840,290" fill="var(--k)"/>';
const SCENE={
 dawn:()=>`<g class="pop"><polygon points="${star(330,128,14,100,72)}" fill="var(--w)"/><polygon points="${star(330,128,14,86,61)}" fill="var(--HOT)"/><path d="M214 92l232-12M206 112l244-12" stroke="var(--w)" stroke-width="7"/></g>`,
 sun:()=>`<g class="pop"><polygon points="${star(356,84,12,74,48)}" fill="var(--k)"/><polygon points="${star(356,84,12,60,39)}" fill="var(--HOT)"/></g>`,
 bento:()=>'<g class="pop" transform="rotate(-8 340 90)"><polygon points="272,48 412,40 418,124 278,132" fill="var(--k)" stroke="var(--w)" stroke-width="6"/><polygon points="284,60 340,57 343,116 288,119" fill="var(--w)"/><path d="M314 76l10 12-12 10-10-12z" fill="var(--HOT)"/><path d="M352 56l50-3 1 26-50 3zM354 90l50-3 1 25-50 3z" fill="var(--i)"/><path d="M262 22l166-6M264 32l166-10" stroke="var(--k)" stroke-width="6"/></g>',
 sun2:()=>`<g class="pop"><polygon points="${star(316,70,12,60,39)}" fill="var(--k)"/><polygon points="${star(316,70,12,48,31)}" fill="var(--HOT)"/><path d="M300 126L284 102l18-20 22 2 10-30 40-6 20 26 32-4 18 28-16 32z" fill="var(--w)" stroke="var(--k)" stroke-width="6"/></g>`,
 train:()=>`<g class="pop"><polygon points="${star(372,60,12,50,33)}" fill="var(--HOT)"/></g><g class="pop"><polygon points="216,72 404,62 432,122 210,132" fill="var(--k)" stroke="var(--w)" stroke-width="6"/><path d="M232 82l34-2v26l-36 2zM276 80l34-2v26l-34 2zM320 77l34-2v26l-34 2zM364 75l30-2 12 26-42 2z" fill="var(--w)"/></g><path d="M196 142l250-8" stroke="var(--k)" stroke-width="7"/>`,
 eve:()=>`<g class="pop"><polygon points="${star(368,52,5,20,9)}" fill="var(--HOT)"/><polygon points="${star(306,34,4,13,5)}" fill="var(--w)"/></g><path d="M226 150V96l30-8v-34l34-6v44l26-4V60l40-8v50l24-6V72l34-8v44l40-4v46z" fill="var(--k)" stroke="var(--w)" stroke-width="5"/><path d="M266 64h8v10h-8zM266 84h8v10h-8zM328 70h8v10h-8zM342 88h8v10h-8zM392 80h8v10h-8zM236 106h8v10h-8z" fill="var(--HOT)"/>`,
 hour:()=>`<g class="pop"><circle cx="350" cy="76" r="58" fill="var(--k)" stroke="var(--w)" stroke-width="6"/><path d="M350 76V30M350 76l-4 -34" stroke="var(--HOT)" stroke-width="8" stroke-linecap="square"/><circle cx="350" cy="76" r="7" fill="var(--w)"/><polygon points="${star(272,34,4,14,5)}" fill="var(--w)"/><polygon points="${star(430,118,4,12,4)}" fill="var(--w)"/><polygon points="${star(300,128,4,10,4)}" fill="var(--HOT)"/></g>`,
 moon:()=>`<g class="pop"><path d="M352 14l-40 26-20 50 16 48 46 24 52-14-48-20-28-42 6-44z" fill="var(--HOT)" stroke="var(--w)" stroke-width="6" stroke-linejoin="bevel"/><polygon points="${star(390,62,4,20,7)}" fill="var(--w)"/><polygon points="${star(250,40,4,13,4)}" fill="var(--w)"/><polygon points="${star(420,112,4,11,4)}" fill="var(--w)"/></g>`};
/* FAKE: the pretend time of the page preview, {s: seconds of the day, t: when it was set}. It runs on like a real clock */
let FAKE=null;const now=()=>{if(FAKE){const s=FAKE.s+Math.floor((Date.now()-FAKE.t)/1e3);return{h:Math.floor(s/3600)%24,m:Math.floor(s/60)%60,x:s%60}}const a=P.get('at');const[h,m,x]=(a||fmt({hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'})).split(':').map(Number);return{h,m,x:x||0}};
const day0=today();
const hhmm=(o,t=now())=>{const h=o.h24==='1'?t.h:t.h%12||12;return h+':'+String(t.m).padStart(2,'0')};
const star=(cx,cy,n,R1,R2,a0=0)=>Array.from({length:n*2},(_,k)=>{const a=(a0+k*180/n)*Math.PI/180,q=k%2?R2:R1;return(cx+q*Math.sin(a)).toFixed(1)+','+(cy-q*Math.cos(a)).toFixed(1)}).join(' ');
const turn=(el,c,a)=>{const g=el.querySelector('.'+c);if(g)g.style.transform=`rotate(${a}deg)`};
const dateTag=(put,put2)=>{const d=new Date(today());put('day',ab(14,8,170,`<span style="font-size:27px">${KJ[d.getUTCDay()]}曜日</span>`));put('dt',ab(318,250,112,`${d.getUTCMonth()+1}月${d.getUTCDate()}日`,'font-size:21px',-2,'tag'))};
const org='style="transform-origin:220px 145px"';
/* five clock faces */
const FACE={
 moment:{own:1,art:()=>slabs('14,132 214,116 220,128 432,108 414,172 444,168 410,238 238,242 234,232 36,252 48,192 8,198'),
  tick(put,o,t,el){const p=part(t.h),d=new Date(today());el.style.setProperty('--sky',`var(--${p[4]})`);
   put('sc',`<svg viewBox="0 0 440 290" style="position:absolute;inset:0;overflow:visible;z-index:-1">${SCENE[p[3]]()}</svg>`);
   put('n',ab(40,132,362,letters(p[1],autoRec(p[1],p[0]),p[1].length>12?46:p[1].length>9?58:72,p[0]),'height:104px',-2,'ls'));
   put('md',ab(12,8,200,`<b style="font-size:46px;line-height:1">${d.getUTCDate()}/${d.getUTCMonth()+1}</b> <span style="font-size:27px;background:var(--w);color:var(--k);padding:0 7px">${KJ[d.getUTCDay()]}</span>`,`color:var(--${p[4]==='p'||p[4]==='q'?'BX':'ON'})`,-3));
   put('jp2',ab(250,246,170,p[2],'font-size:27px;letter-spacing:.1em',-2,'tag'))}},
 orbit:{art:()=>`<g fill="none" stroke="var(--p)" stroke-width="2"><circle cx="220" cy="145" r="64" stroke-dasharray="3 9"/><circle cx="220" cy="145" r="97" stroke-dasharray="26 7"/><circle cx="220" cy="145" r="129" stroke="var(--m)" stroke-dasharray="2 11.510"/></g>
   <g class="hand hx" ${org}>${[1,2,3,4,5].map(k=>`<polygon points="${star(220,16,4,9-k*1.4,3)}" fill="var(--HOT)" opacity="${.62-k*.11}" transform="rotate(${-k*6.500} 220 145)"/>`).join('')}<polygon points="${star(220,16,4,16,5)}" fill="var(--HOT)"/></g>
   <g class="hand hm" ${org}><polygon points="204,40 214,31 230,33 237,46 229,61 213,62 203,53" fill="var(--p)" stroke="var(--w)" stroke-width="4"/><polygon points="190,58 251,30 254,37 193,65" fill="var(--w)"/></g>
   <g class="hand hh" ${org}><polygon points="208,72 222,67 234,76 235,90 222,97 208,92" fill="var(--i)" stroke="var(--w)" stroke-width="4"/></g>
   <g class="pop"><polygon points="${star(220,145,11,50,34,8)}" fill="var(--w)"/><polygon points="${star(220,145,11,43,29,8)}" fill="var(--k)"/></g>`,
  tick(put,o,t){put('n',ab(178,116,84,letters(String(o.h24==='1'?t.h:t.h%12||12),[['A','w',-5,1.1],['D','i',5,.86]],44,3),'height:58px;width:84px;justify-content:center',0,'ls'));put('tm',ab(14,246,150,`<b style="font-size:28px">${hhmm(o,t)}</b>`,'',-3,'tag hard'))}},
 blade:{art:()=>`<polygon points="${star(220,145,12,138,128,6)}" fill="var(--w)"/><polygon points="${star(220,145,12,131,121,6)}" fill="var(--k)"/>
   ${[...Array(60)].map((_,k)=>k%5?`<path d="M220 30v7" stroke="var(--m)" stroke-width="2" transform="rotate(${k*6} 220 145)"/>`:'').join('')}
   ${['十二','一','二','三','四','五','六','七','八','九','十','十一'].map((c,k)=>{const a=k*Math.PI/6,X=220+101*Math.sin(a),Y=145-101*Math.cos(a),b=k%3===0;return(b?`<polygon points="${X-19},${Y-16} ${X+17},${Y-19} ${X+20},${Y+15} ${X-17},${Y+18}" fill="var(--i)"/>`:'')+`<text x="${X}" y="${Y+(b?9:7)}" text-anchor="middle" font-family="DotGothic16" font-size="${k===0?19:b?26:19}" fill="var(${b?'--ON':'--w'})">${c}</text>`}).join('')}
   <g class="hand hh" ${org}><polygon points="211,160 206,112 220,76 232,108 229,160" fill="var(--w)" stroke="var(--k)" stroke-width="3"/></g>
   <g class="hand hm" ${org}><polygon points="214,170 211,92 222,38 229,96 227,170" fill="var(--p)" stroke="var(--k)" stroke-width="3"/></g>
   <g class="hand hx" ${org}><polygon points="218,184 219,34 221,34 223,184" fill="var(--HOT)"/><polygon points="211,176 220,190 230,176 220,168" fill="var(--HOT)"/></g><polygon points="${star(220,145,5,13,6)}" fill="var(--k)" stroke="var(--w)" stroke-width="3"/>`,
  tick(put,o,t){put('tm',ab(14,246,150,`<b style="font-size:26px">${hhmm(o,t)}</b>`,'',-3,'tag hard'))}},
 city:{art:()=>{const B=[[0,150,58],[58,112,50],[108,172,44],[152,86,56],[208,140,48],[256,64,50],[306,128,54],[360,100,44],[404,158,40]];let s='',c=0;
   s+=`<g class="hand hsky" ${'style="transform-origin:220px 300px"'}><g class="sun"><polygon points="${star(220,52,10,34,22)}" fill="var(--w)"/><polygon points="${star(220,52,10,26,17)}" fill="var(--HOT)"/></g><g class="moon"><path d="M232 20l-16 10-8 20 6 22 20 12 20-6-20-8-12-18 2-18z" fill="var(--HOT)" stroke="var(--w)" stroke-width="4" stroke-linejoin="bevel"/></g></g>`;
   s+=B.map(([x,y,w],k)=>`<polygon points="${x-3},${y+(k%2?6:-4)} ${x+w},${y+(k%2?-6:4)} ${x+w},270 ${x-3},270" fill="var(--w)"/><polygon points="${x},${y+(k%2?11:1)} ${x+w-3},${y+(k%2?-1:9)} ${x+w-3},270 ${x},270" fill="var(--k)"/>`).join('');
   const spots=[];B.forEach(([x,y,w])=>{for(let Y=y+20;Y<232;Y+=19)for(let X=x+8;X<x+w-12;X+=14)spots.push([X,Y])});
   sd=77;for(let k=spots.length-1;k>0;k--){const j=Math.floor(R(0,k+1));[spots[k],spots[j]]=[spots[j],spots[k]]}
   s+=spots.slice(0,60).map(([X,Y])=>`<rect class="win" x="${X}" y="${Y}" width="8" height="11"/>`).join('');
   return s+`<rect x="0" y="246" width="440" height="44" fill="var(--k)"/><path d="M0 246h440M0 276h440" stroke="var(--w)" stroke-width="3"/>${bars(4,279,8,60,'var(--m)')}<g class="tr hand"><polygon points="-86,250 -6,250 6,272 -90,272" fill="var(--HOT)"/><path d="M-78 256h14v8h-14zM-58 256h14v8h-14zM-38 256h14v8h-14zM-18 256h12l4 8h-16z" fill="var(--k)"/></g>`},
  tick(put,o,t,el){const night=t.h<6||t.h>=18,f=((t.h+24-(night?18:6))%24+t.m/60)/12;turn(el,'hsky',-62+124*f);
   put('sky2','');el.querySelector('.sun').style.display=night?'none':'';el.querySelector('.moon').style.display=night?'':'none';
   el.querySelectorAll('.win').forEach((w,k)=>w.setAttribute('class','win'+(k<t.m?' on':k===t.m?' now':'')));
   const tr=el.querySelector('.tr');tr.style.transition=t.x?'transform 1s linear':'none';tr.style.transform=`translateX(${t.x*9}px)`;}}};
/* Each widget: size, art, and tick() for the parts that change. put(slot,html) only redraws when the text differs. */
const W={
 clock:{W:440,H:290,o:{face:'moment',h24:'0'},f:[['face','Style',{moment:'Time of day',cafe:'Leblanc',station:'Station',shibuya:'Shibuya',city:'City',orbit:'Orbit',blade:'Blades'}],['h24','24 hour','checkbox']],bg:'d',seed:88,
  back:o=>(o.face==='moment'?dots(-60,0,34,18,18,'var(--n)').replace(/<circle/g,'<circle opacity=".45"'):grid('var(--i)'))+(o.face==='city'||o.face==='moment'?'':'<g class="sh">'+shards(410,30,14,120,235,150,300,'s'+uid++)+'</g>'),
  art:o=>(FACE[o.face]||FACE.moment).art(),
  tick(put,o,el,st){const t=now(),sec=(today()-day0)/1e3+t.h*3600+t.m*60+t.x;turn(el,'hx',sec*6);turn(el,'hm',Math.floor(sec/60)*6+(t.x/10));turn(el,'hh',sec/120);
   (FACE[o.face]||FACE.moment).tick(put,o,t,el);if(!FACE[o.face]?.own){dateTag(put);if(o.face==='city')put('day','')}
   put('pk',st.i?`<div style="position:absolute;inset:0;background:var(--k);clip-path:polygon(0 8%,100% 0,100% 92%,0 100%);z-index:4">${ab(44,72,330,letters(hhmm(o,t),timeRec(hhmm(o,t)),104,3),'height:140px',-3,'ls')}${ab(350,190,80,`<b style="font-size:38px">${String(t.x).padStart(2,'0')}</b>`,'background:var(--HOT);color:var(--HT)',-4,'tag')}</div>`:'');return 1e3},
  on(el,o,st,re,ui){ui('<button class="hit" style="z-index:5" aria-label="Show the exact time"></button>');el.querySelector('.hit').onclick=()=>{st.i^=1;re()}}},
 countdown:{W:440,H:290,o:{title:'',date:'',list:''},f:[['list','Events','textarea']],bg:'p',seed:12,
  back:()=>dots(0,8,20,8,18,'var(--m)')+'<g class="sh">'+shards(70,250,26,-75,5,180,430,'s'+uid++)+'</g>',
  art:()=>slabs('20,84 190,62 196,78 372,50 356,112 392,108 350,222 180,214 176,226 40,238 54,160 10,166'),
  async tick(put,o,el,st){let L=parseE(o.list);if(!L.length&&o.date)L=parseE(o.date+' '+(o.title||'My event'));if(!L.length)L=parseE(await text('events.txt'));if(!L.length)L=parseE(EVENTS);
   const T0=today(),up=L.filter(e=>e.t>=T0);L=up.length?up:L.slice(-1);st.n=L.length;const e=L[st.i%L.length],n=Math.round((e.t-T0)/DAY),a=Math.abs(n),s=n?String(a):'NOW!',w=Math.floor(a/7),d=a%7;
   const nm=esc(e.n),fs=nm.length<=7?80:nm.length<=10?62:nm.length<=14?46:nm.length<=20?34:28,nf=s.length>=3?64:s.length===2?84:96,wd=show(e.t,{weekday:'short',day:'numeric',month:'short'}),sub=n===0?'It is happening today':(a>=7?w+(w===1?' week':' weeks')+(d?' '+d+(d===1?' day':' days'):''):(n>0?'Almost here':'Done'))+' / '+wd,hot2=n>=0&&n<=1?'--bad':n>=0&&n<=7?'--warn':'--HOT';
   put('n',`<div class="du"><div class="dbg"></div><div class="dl">${n<0?'Days since':'Days until'}</div><div class="dtt" style="font-size:${fs}px">${nm}</div><div class="dnum" style="background-color:var(${hot2});font-size:${nf}px"><span>${s}</span></div><div class="dstrip">${esc(sub)}</div>${L.length>1?'<div class="dnext">NEXT &#9656;</div>':''}</div>`);
   put('dots',L.length>1?`<svg viewBox="0 0 440 290" style="position:absolute;inset:0">${L.slice(0,8).map((_,k)=>`<polygon points="${20+k*17},262 ${32+k*17},260 ${29+k*17},276 ${17+k*17},278" fill="var(${k===st.i%L.length?'--k':'--m'})"/>`).join('')}</svg>`:'');return 6e4},
  on(el,o,st,re,ui){ui('<button class="hit" aria-label="Next event"></button>');el.querySelector('.hit').onclick=()=>{st.i=(st.i+1)%(st.n||1);re()}}},
 weather:{W:440,H:290,o:{place:'Clayton',lat:'-37.915',lon:'145.13'},f:[['place','Suburb','text']],bg:'q',
  back:()=>grid('var(--g)')+'<g class="sh">'+shards(350,130,26,100,260,180,430,'s'+uid++)+'</g>',seed:640,
  art:()=>'<rect x="-900" y="0" width="2240" height="34" fill="var(--i)"/>'+T(14,24,19,'var(--ON)','天気.exe')+slabs('16,84 180,66 186,80 330,62 314,124 344,120 306,216 34,232 46,164 8,170')+'<polygon points="-900,264 440,232 440,290 -900,290" fill="none"/><polygon points="0,238 440,230 440,292 0,292" fill="var(--k)"/><polygon points="0,243 440,235 440,292 0,292" fill="var(--w)"/>',
  async tick(put,o,el,st){try{
    if(!st.j||st.k!==o.lat+o.lon||Date.now()-st.at>17e5){const r=await fetch('https://api.open-meteo.com/v1/forecast?latitude='+encodeURIComponent(o.lat)+'&longitude='+encodeURIComponent(o.lon)+'&current=temperature_2m,weather_code,apparent_temperature,wind_speed_10m&hourly=temperature_2m,precipitation_probability&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,uv_index_max,sunset&forecast_days=4&timezone='+encodeURIComponent(TZ));
    if(!r.ok)throw 0;st.j=await r.json();st.k=o.lat+o.lon;st.at=Date.now()}const j=st.j,d=j.daily,X=Math.round,[ic,jp]=sky(j.current.weather_code),t=X(j.current.temperature_2m)+'°';
    put('n',ab(46,74,240,letters(t,[...t].map((c,k)=>c==='°'?['B','n',0,.8]:[['T','w',-5,1.1],['A','i',5,1.02],['B','w',-4,1]][k%3]),106,4),'height:150px',0,'ls'));
    put('ic',`<svg class="pop" viewBox="-8 -8 128 128" style="position:absolute;left:300px;top:78px;width:130px" role="img" aria-label="${ic}">${WX[ic]}</svg>`);
    put('sky',ab(110,5,280,jp,'font-size:19px;color:var(--ON)'));
    put('pl',ab(14,243,150,`<b style="font-size:20px">${esc(o.place).toUpperCase()}</b>`,'color:var(--k)'));
    put('lo',ab(14,267,150,`${X(d.temperature_2m_min[0])}-${X(d.temperature_2m_max[0])}°  雨${X(d.precipitation_probability_max[0]??0)}%`,'font-size:17px;color:var(--DT)'));
    put('nx',ab(178,250,248,[1,2,3].map(i=>KJ[new Date(num(d.time[i])).getUTCDay()]+X(d.temperature_2m_max[i])+'°').join('&nbsp; '),'font-size:23px;color:var(--DT)'));
    const uv=d.uv_index_max?.[0],rain=d.precipitation_probability_max[0]??0,H=j.hourly;let pn='';
    if(st.i===1&&H){const h0=now().h,ix=[0,2,4,6,8,10,12].map(q=>h0+q).filter(q=>H.temperature_2m[q]!=null),ts=ix.map(q=>H.temperature_2m[q]),lo=Math.min(...ts),hi=Math.max(...ts);
     pn=ix.map((q,k)=>{const x=34+k*55,hh=34+60*(ts[k]-lo)/((hi-lo)||1),y=196-hh,w=H.precipitation_probability[q]??0;return`<polygon points="${x},${y+4} ${x+38},${y} ${x+36},196 ${x-2},197" fill="var(${k?w>=50?'--p':'--i':'--HOT'})"/><text x="${x+18}" y="${y-8}" text-anchor="middle" font-family="Archivo Black" font-size="17" fill="var(--w)">${X(ts[k])}°</text><text x="${x+18}" y="217" text-anchor="middle" font-family="DotGothic16" font-size="16" fill="var(--w)">${k?(q%12||12)+(q%24<12?'am':'pm'):'Now'}</text><text x="${x+18}" y="190" text-anchor="middle" font-family="DotGothic16" font-size="14" fill="var(${k?w>=50?'--PT':'--ON':'--HT'})">${w}%</text>`}).join('')}
    if(st.i===2){const it=[['Feels like',X(j.current.apparent_temperature??0)+'°'],['Wind',X(j.current.wind_speed_10m??0)+' km/h'],['UV today',uv==null?'-':X(uv)],['Sunset',(d.sunset?.[0]||'').slice(11).replace(/^(\d+):/,(m,h)=>(h%12||12)+':')||'-']];
     pn=it.map(([l,v],k)=>`<text x="${44+(k%2)*200}" y="${82+(k>>1)*56}" font-family="DotGothic16" font-size="17" fill="var(--p)">${l}</text><text x="${44+(k%2)*200}" y="${106+(k>>1)*56}" font-family="Archivo Black" font-size="25" fill="var(--w)">${v}</text>`).join('')+`<polygon points="36,180 408,172 404,204 40,212" fill="var(--HOT)"/><text x="52" y="201" font-family="Archivo Black" font-size="18" fill="var(--HT)">${rain>=50?'Take an umbrella':uv>=3?'Sunscreen on, UV gets to '+X(uv):X(d.temperature_2m_max[0])<16?'Bring a jacket':'No umbrella needed'}</text>`}
    if(pn){put('n','');put('ic','')}put('pn',pn?`<svg viewBox="0 0 440 290" style="position:absolute;inset:0;z-index:3"><polygon points="8,46 432,40 428,224 14,230" fill="var(--w)"/><polygon points="14,52 427,46 422,219 20,224" fill="var(--k)"/>${pn}</svg>`:'');
   }catch(e){put('n',ab(46,74,240,letters('--°',[['A','w',-5,1],['A','i',5,1],['B','n',0,.8]],106,4),'height:150px',0,'ls'));put('pl',ab(14,252,410,'No weather right now. Trying again in 30 minutes.','font-size:18px;color:var(--DT)'))}return 18e5},
  on(el,o,st,re,ui){ui('<button class="hit" style="z-index:5" aria-label="Switch between now, hourly and details"></button>');el.querySelector('.hit').onclick=()=>{st.i=(st.i+1)%3;re()}}},
 semester:{W:880,H:290,o:{},f:[],bg:'d',
  back:()=>grid('var(--i)')+'<g class="sh">'+shards(120,150,34,-16,14,260,560,'s'+uid++)+'</g>',seed:77,
  art:()=>slabs('24,70 330,44 338,60 700,34 684,86 726,82 676,178 380,184 376,172 46,196 62,140 12,146'),
  tick(put,o,el,st){const p=phase(today()),pk=st.i,x=(pk?'Week '+pk:p.big).toUpperCase();el.querySelectorAll('.wkb').forEach((b,k)=>b.setAttribute('aria-pressed',k+1===pk));
   put('jp',ab(18,8,500,`<span style="font-size:27px">第${p.s.name.slice(-1)}学期</span> <b style="font-size:17px;color:var(--AC)">${p.s.name.toUpperCase()} ${p.s.start.slice(0,4)}</b>`));
   put('n',ab(62,50,590,letters(x,autoRec(x,0),92,6),'height:134px',-1.5,'ls'));
   put('wk',`<svg viewBox="0 0 880 290">${Array.from({length:12},(_,k)=>{const X=24+k*69,on=k+1<p.wk,now=pk?k+1===pk:k+1===p.wk&&!p.brk;return`<polygon points="${X+8},${now?204:212} ${X+64},${now?200:210} ${X+56},${now?250:240} ${X},${now?252:242}" fill="var(${now?'--NW':on?'--p':'--k'})" ${on||now?'':'stroke="var(--m)" stroke-width="2"'}/><text x="${X+32}" y="233" text-anchor="middle" font-family="Archivo Black" font-size="${now?22:16}" fill="var(${now?'--NT':on?'--PT':'--w'})">${k+1}</text>`}).join('')}</svg>`);
   const ws=num(p.s.start)+(pk-1+(pk>p.s.before?1:0))*7*DAY,wd=Math.round((ws-today())/DAY),wn=pk?show(ws,{day:'numeric',month:'short'})+' to '+show(ws+4*DAY,{day:'numeric',month:'short'})+(wd>0?', in '+wd+(wd===1?' day':' days'):''):p.note;
   const hot=!pk&&(p.big==='Exams'||p.big==='SWOTVAC');
   put('nt',ab(500,252,356,`<b style="font-size:19px">${wn}</b>`,hot?'background:var(--warn);color:#0b0b0b':'',-1,'tag'));return 6e4},
  on(el,o,st,re,ui){ui(Array.from({length:12},(_,k)=>`<button class="mini ghost wkb" style="left:${24+k*69}px;top:200px;width:62px;height:50px" aria-label="Week ${k+1}"></button>`).join(''));el.querySelectorAll('.wkb').forEach((b,k)=>b.onclick=()=>{st.i=st.i===k+1?0:k+1;re()})}},
 focus:{W:440,H:290,o:{work:'25',rest:'5'},f:[['work','Focus','number'],['rest','Break','number']],bg:'i',
  back:()=>dots(0,8,24,16,18,'var(--n)')+'<g class="sh">'+shards(400,250,24,170,265,180,430,'s'+uid++)+'</g>',seed:31,
  art:()=>slabs('18,72 200,54 206,68 424,44 406,112 438,108 398,204 220,208 216,196 36,220 50,154 8,160'),
  init(put,o,el){let mode=1,left=o.work*60,end=0,ac;const done=()=>{const z=store.get('uw2:sessions',{});return z.d===iso()?z.n:0};
   const ding=()=>{if(!ac)return;[0,.16,.32].forEach((t,k)=>{const n=ac.createOscillator(),g=ac.createGain();n.type='triangle';n.frequency.value=[659,784,1047][k];g.gain.setValueAtTime(.2,ac.currentTime+t);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t+.4);n.connect(g).connect(ac.destination);n.start(ac.currentTime+t);n.stop(ac.currentTime+t+.45)})};const go=()=>{
    if(end){left=Math.max(0,Math.round((end-Date.now())/1e3));if(!left){if(mode){const z=done();store.set('uw2:sessions',{d:iso(),n:z+1})}ding();end=0;mode^=1;left=(mode?o.work:o.rest)*60}}
    const t=Math.floor(left/60)+':'+String(left%60).padStart(2,'0');
    put('lb',ab(16,10,300,`<span style="font-size:28px">${mode?'集中':'休憩'}</span> <b style="font-size:18px">${mode?'FOCUS':'BREAK'}</b>`,mode?'color:var(--ON)':'color:#0b0b0b;background:var(--ok);padding:0 10px'));
    put('n',ab(44,58,340,letters(t,timeRec(t),100,8),'height:150px',0,'ls'));
    const z=done();put('ss',`<svg viewBox="0 0 440 290" style="position:absolute;inset:0" role="img" aria-label="${z} sessions done today">${Array.from({length:Math.max(4,Math.min(z,8))},(_,k)=>`<polygon points="${star(214+k*24,27,5,11,5)}" fill="var(${k<z?'--HOT':'--k'})" stroke="var(--w)" stroke-width="2"/>`).join('')}</svg>`);
    el.querySelector('.play').textContent=end?'PAUSE':'START'};
   el.querySelector('.fr').insertAdjacentHTML('beforeend','<div style="position:absolute;z-index:6;left:24px;top:232px;display:flex;gap:10px"><button class="act play">START</button><button class="act rs">RESET</button><button class="act m5" aria-label="5 minutes less">-5</button><button class="act p5" aria-label="5 minutes more">+5</button></div>');
   const add=q=>{go();left=Math.max(60,Math.min(10800,left+q));if(end)end=Date.now()+left*1e3;go()};el.querySelector('.m5').onclick=()=>add(-300);el.querySelector('.p5').onclick=()=>add(300);
   el.querySelector('.play').onclick=()=>{try{ac=ac||new AudioContext()}catch(e){}go();end=end?0:Date.now()+left*1e3;go()};
   el.querySelector('.rs').onclick=()=>{end=0;mode=1;left=o.work*60;go()};return go},tick(){return 250}},
 month:{W:440,H:420,o:{},f:[],bg:'q',
  back:()=>grid('var(--g)')+'<g class="sh">'+shards(380,70,24,95,200,180,430,'s'+uid++)+'</g>',seed:9,
  art:()=>slabs('14,26 220,12 226,24 400,8 388,58 420,56 384,106 200,108 196,98 32,116 44,78 6,82')+'<polygon points="10,128 432,120 426,408 16,414" fill="var(--k)"/><polygon points="16,134 426,127 420,402 22,408" fill="var(--w)"/>',
  tick(put,o,el,st){const t=today(),d0=new Date(t),d=new Date(Date.UTC(d0.getUTCFullYear(),d0.getUTCMonth()+st.i,1)),y=d.getUTCFullYear(),m=d.getUTCMonth(),f=(new Date(Date.UTC(y,m,1)).getUTCDay()+6)%7,len=new Date(Date.UTC(y,m+1,0)).getUTCDate(),x=show(+d,{month:'long'}).toUpperCase();
   put('n',ab(44,14,258,letters(x,autoRec(x,m),56,m+2),'height:92px',-2,'ls'));
   let h='<div style="position:absolute;left:30px;top:138px;width:380px;height:262px;display:grid;grid-template-columns:repeat(7,1fr);align-items:center;text-align:center;font-family:\'Archivo Black\';font-size:19px;color:var(--k)">'+[...'月火水木金土日'].map(c=>`<span style="font:20px DotGothic16;color:var(--DT)">${c}</span>`).join('')+'<i></i>'.repeat(f);
   for(let k=1;k<=len;k++)h+=Date.UTC(y,m,k)===t?`<span class="l" style="--n0:1;background:var(--HOT);color:var(--HT);padding:7px 4px;margin:0 4px;transform:rotate(-7deg);clip-path:polygon(4% 8%,100% 0,94% 100%,0 92%)">${k}</span>`:`<button class="dd" data-d="${Date.UTC(y,m,k)}" aria-pressed="${st.s===Date.UTC(y,m,k)}">${k}</button>`;
   put('g',h+'</div>');const w=st.s!=null?Math.round((st.s-t)/DAY):0;put('in',st.s!=null&&w?ab(262,96,170,`<b style="font-size:18px">${Math.abs(w)} ${Math.abs(w)===1?'day':'days'} ${w>0?'away':'ago'}</b>`,'background:var(--HOT);color:var(--HT)',-3,'tag'):'');return 6e4},
  on(el,o,st,re,ui){ui('<button class="mini" style="left:318px;top:14px;width:34px;height:32px" aria-label="Previous month">&lt;</button><button class="mini" style="left:356px;top:12px;width:34px;height:32px" aria-label="Next month">&gt;</button>');const[a,b]=el.querySelectorAll('.mini');a.onclick=()=>{st.i--;re()};b.onclick=()=>{st.i++;re()};el.addEventListener('click',e=>{const q=e.target.closest('.dd');if(q){st.s=st.s===+q.dataset.d?null:+q.dataset.d;re()}})}},
 calendar:{W:880,H:600,o:{sun:'0',list:''},f:[['sun','Week starts Sunday','checkbox']],ph:{list:'2027-03-01 Semester 1'},bg:'i',seed:6,
  back:()=>'',
  art:()=>{const NEED=Math.min(1400,Math.max(0,Math.round((VA*600/.95-880)/2)+(VA*600/.95>900?60:0))),XR=880+NEED,XL=-NEED,pts=(R,k=5)=>Array.from({length:k*2},(_,j)=>{const a=-Math.PI/2+j*Math.PI/k,r=j%2?R*.44:R;return(Math.cos(a)*r).toFixed(1)+','+(Math.sin(a)*r).toFixed(1)}).join(' '),
   COL=['var(--w)','var(--i)'],r=1.6,t=r*r,
   win=(id,cx,cy,R,rot,out,dur)=>{let S='';for(let k=-2;k<=9;k++){const Rk=3*Math.pow(r,k+2);if(Rk>R*t*1.25)break;S=`<polygon points="${pts(Rk)}" fill="${COL[((k%2)+2)%2]}"/>`+S}return`<clipPath id="${id}"><polygon transform="translate(${cx} ${cy}) rotate(${rot})" points="${pts(R)}"/></clipPath><g clip-path="url(#${id})"><g transform="translate(${cx} ${cy}) rotate(${rot})"><g><animateTransform attributeName="transform" type="scale" values="${out?'1;'+t:t+';1'}" dur="${dur}s" repeatCount="indefinite"/>${S}</g></g></g>`};
   let n=0,sd=7;const rnd=()=>(sd=(sd*9301+49297)%233280)/233280,W=[];
   for(let y=-60,row=0;y<700;y+=100,row++)for(let x=410+(row%2)*66;x<Math.max(1060,XR+170);x+=132){const R=145+rnd()*40;W.push([x+rnd()*16-8,y+rnd()*16-8,R,rnd()*72,rnd()<.5?1:0,(5+rnd()*5)/1.5])}
   W.sort((a,b)=>b[2]-a[2]);
   return'<clipPath id="ffl"><polygon points="'+(XL-40)+',-40 '+(XR+80)+',-40 '+(XR+80)+',660 '+(XL-40)+',660"/></clipPath><g clip-path="url(#ffl)"><g class="room"><g>@@ROOM@@</g><g transform="scale(-1 1)">@@ROOM@@</g><g transform="translate(3344 0) scale(-1 1)">@@ROOM@@</g></g><g class="fut"></g></g><clipPath id="swc"><polygon class="sw" style="--e:'+(XR+120)+'px" points="150,-40 9000,-40 9000,660 0,660"/></clipPath><clipPath id="kdb"><polygon points="619,-40 '+(XR+80)+',-40 '+(XR+80)+',660 467,660"/></clipPath><g class="stars" clip-path="url(#swc)"><clipPath id="kds"><polygon points="619,-40 '+(XR+80)+',-40 '+(XR+80)+',660 467,660"/></clipPath><polygon points="619,-40 '+(XR+80)+',-40 '+(XR+80)+',660 467,660" fill="var(--i)"/><g clip-path="url(#kds)">'+W.map(w=>win('kw'+(n++),...w)).join('')+'</g><polygon points="619,-40 645,-40 493,660 467,660" fill="var(--w)"/></g><g clip-path="url(#kdb)"><polygon class="sw" style="--e:'+(XR+120)+'px" points="150,-40 330,-40 180,660 0,660" fill="#fff"/></g>'},

  async tick(put,o,el,st){
   const t=today(),dt=new Date(t),V=new Date(Date.UTC(dt.getUTCFullYear(),dt.getUTCMonth()+(st.i||0),1)),y=V.getUTCFullYear(),m=V.getUTCMonth(),len=new Date(Date.UTC(y,m+1,0)).getUTCDate();
   let L=parseE(o.list);if(!L.length)L=parseE(await text('events.txt'));if(!L.length)L=parseE(EVENTS);
   const fmd=ms=>{const d=new Date(ms);return d.getUTCDate()+'/'+(d.getUTCMonth()+1)},ev={},mid={};L.forEach(e=>{const lab=e.e?e.n+' ('+fmd(e.t)+'–'+fmd(e.e)+')':e.n;(ev[e.t]=ev[e.t]||[]).push(lab);if(e.e){(ev[e.e]=ev[e.e]||[]).push(lab);for(let d=e.t+864e5;d<e.e;d+=864e5)(mid[d]=mid[d]||[]).push(lab)}});
   if(st.s==null||new Date(st.s).getUTCMonth()!==m||new Date(st.s).getUTCFullYear()!==y)st.s=(t>=Date.UTC(y,m,1)&&t<=Date.UTC(y,m,len))?t:Date.UTC(y,m,1);
   const sun=o.sun==='1',f=(new Date(Date.UTC(y,m,1)).getUTCDay()+(sun?0:6))%7,names=sun?['SUN','MON','TUE','WED','THU','FRI','SAT']:['MON','TUE','WED','THU','FRI','SAT','SUN'];
   const cells=[...Array(f).fill(0),...Array.from({length:len},(_,k)=>k+1)];while(cells.length%7)cells.push(0);
   const tw=ms=>{const q=phase(ms);return q.wk>=1&&q.wk<=12&&!q.brk&&q.big.startsWith('Week')};
   let g='<div class="cal'+(cells.length>35?' r6':'')+'"><div class="cr cn">'+names.map(n=>`<span>${n}</span>`).join('')+'</div>';
   for(let r=0;r<cells.length/7;r++){const row=cells.slice(r*7,r*7+7),wd=row.filter((c,k)=>c&&((k+(sun?0:1))%7)%6!==0&&((k+(sun?6:0))%7)<5||false),days=row.map((c,k)=>({c,w:(k+(sun?0:1))%7})).filter(x=>x.c&&x.w>=1&&x.w<=5).map(x=>phase(Date.UTC(y,m,x.c))),tf=days.find(q=>q.wk>=1&&q.wk<=12&&!q.brk&&q.big.startsWith('Week')),wk=tf?tf.wk:0,bk=!wk&&days.length&&!days.some(q=>/^(SWOTVAC|Exams)/.test(q.big))&&days.some(q=>/break|year done/i.test(q.big));g+=`<div class="cr${wk?' tw':''}">${wk?`<sub class="wn"><em class="ss">S${SEMS.indexOf(tf.s)+1}</em>W${wk}</sub>`:bk?`<sub class="wn bk">BREAK</sub>`:''}`;for(const c of row){if(!c){g+='<i></i>';continue}const ms=Date.UTC(y,m,c),dw=new Date(ms).getUTCDay();g+=`<button class="cd${dw===6?' sa':dw===0?' su':''}${ms===t?' on':''}${ms===t?' td':''}${ms<t?' ps':''}${ev[ms]?' ev':''}${mid[ms]?' mid':''}" data-d="${ms}">${c}${ev[ms]&&ms!==t?`<i class="ks" data-n="${esc(ev[ms].join(' / '))}"></i>`:mid[ms]&&ms!==t?`<i class="ks mid" data-n="${esc(mid[ms].join(' / '))}"></i>`:''}</button>`}let sg='';L.forEach(e=>{if(!e.e)return;let a=-1,b=-1;row.forEach((c,k)=>{if(!c)return;const q=Date.UTC(y,m,c);if(q>=e.t&&q<=e.e){if(a<0)a=k;b=k}});if(a<0)return;const ma=Date.UTC(y,m,row[a]),mb=Date.UTC(y,m,row[b]),l0=(a+(ma===e.t?.5:0))/7*100,r0=(b+(mb===e.e?.5:1))/7*100;sg+=`<b class="dur" style="left:${l0}%;width:${r0-l0}%"></b>`});g+=sg+'</div>'}
   put('g',g+'</div>');
   const x=show(+V,{month:'long'}).toUpperCase();put('n',ab(14,13,420,letters(x,autoRec(x,m),64,m+3,(st.i||0)===0?1:0),'height:76px',-2,'ls'));put('yr',ab(214,82,140,`<b style="font-size:20px">${y}</b>`,'',-4,'tag hard'));
   const up=L.slice().sort((p,q)=>p.t-q.t).slice(0,80),ph=phase(t),fm=ms=>{const d=new Date(ms);return d.getUTCDate()+'/'+(d.getUTCMonth()+1)};
   put('log',`<div class="pad kd"><h4>${KDH}</h4><ul>${up.length?up.map(e=>{const d=new Date(e.t),td=new Date(t);return`<li class="${(e.e||e.t)<t?'pst':''}${e.e?' rg':''}" data-off="${(d.getUTCFullYear()-td.getUTCFullYear())*12+d.getUTCMonth()-td.getUTCMonth()}"><b>${fm(e.t)}${e.e?`<s>→ ${fm(e.e)}</s>`:''}</b><i class="kh"></i>${esc(e.n)}</li>`}).join(''):'<li class="no">Nothing coming up</li>'}</ul></div>`);{let tg='BREAK';for(let c=1;c<=len;c++){const q=phase(Date.UTC(y,m,c));if(q.s&&!/^(O Week|Break|Year done)/.test(q.big)){tg='SEMESTER '+(SEMS.indexOf(q.s)+1);break}}put('now',ab(306,82,260,`<b style="font-size:20px">${esc(tg)}</b>`,'',3,'tag hard'));{const T=new Date(t),cm=T.getUTCFullYear()===y?T.getUTCMonth():-1,dx=33,dy=96;put('dts',ab(dx,dy,260,Array.from({length:12},(_,i)=>`<i class="${i===m?'v':''}${i===cm?' c':''}"></i>`).join(''),'',-4,'dts'))}}
   if(!st.ks){st.ks=1;const u=el.querySelector('.pad.kd ul'),f=u&&u.querySelector('li:not(.pst)');if(f)u.scrollTop=Math.max(0,f.offsetTop-u.offsetTop-6)}
   if(st.rl){st.rl=0;const A=(q,d0,dk,dy,sc)=>el.querySelectorAll(q).forEach((x,k)=>x.animate([{translate:'0 -'+dy+'px',scale:''+sc},{translate:'0 0',scale:'1'}],{duration:160,delay:d0+k*dk,easing:'cubic-bezier(.2,1.7,.4,1)',fill:'backwards'}));A('.ls .l',0,10,22,1.18);A('.ab.tag',15,15,22,1.18);A('.cal .cn span',25,6,22,1.18);A('.cal .wn',35,15,22,1.18);A('.dts i',20,6,22,1.18);A('.cal .cd',35,3,12,1.1)}
   return 6e4},
  on(el,o,st,re,ui){ui('<button class="mini" style="left:128px;top:548px;width:44px;height:44px" aria-label="Previous month (Q)">&lt;</button><button class="mini" style="left:352px;top:548px;width:44px;height:44px" aria-label="Next month (E)">&gt;</button><button class="mini tdy" style="left:182px;top:550px;width:160px;height:40px" aria-label="Jump to today (T)">TODAY</button>');
   const mv=d=>{st.i=(st.i||0)+d;st.s=null;st.rl=1;re()},[a,b,c]=el.querySelectorAll('.mini');el.addEventListener('click',e=>{const li=e.target.closest&&e.target.closest('.pad.kd li[data-off]');if(li){st.i=+li.dataset.off;st.s=null;st.rl=1;re()}});a.onclick=()=>mv(-1);b.onclick=()=>mv(1);const go=()=>{st.i=0;st.s=null;st.rl=1;re()};c.onclick=go;
   ;
   keys(el,e=>{const k=e.key;if(k==='q'||k==='Q')mv(-1);else if(k==='e'||k==='E')mv(1);else if(k==='t'||k==='T')go()})}},
 tasks:{W:880,H:620,o:{list:''},f:[['list','Tasks','textarea']],ph:{list:'Buy a notebook | B | new'},bg:'k',seed:14,
  back:()=>'',art:()=>rays(110,330,22,'var(--i)','r'+uid++),
  async tick(put,o,el,st){
   let L=parseT(o.list);if(!L.length)L=parseT(await text('tasks.txt'));if(!L.length)L=parseT(TASKS);
   const ov=store.get('uw2:ts',{});L=L.map(x=>({...x,s:ov[x.n]||x.s}));const so=st.so||0,Rk={d:0,n:1,x:2};
   if(so===1)L.sort((a,b)=>Rk[a.s]-Rk[b.s]);else if(so===2)L.sort((a,b)=>a.p.localeCompare(b.p));
   st.L=L;const N=L.length;st.sel=Math.max(0,Math.min(st.sel||0,N-1));const K=7,w=WIN(st.sel,N,K),done=L.filter(x=>x.s==='x').length,pc=N?done/N*100:0,lab={n:'NEW',d:'ON IT',x:'DONE!'},ia=st.an?'':' ia';st.an=1;
   el.querySelectorAll('.tab').forEach(b=>b.classList.toggle('on',+b.dataset.s===so));
   put('rows',`<div style="position:absolute;left:372px;top:132px;width:470px;height:${K*60}px">${L.slice(w,w+K).map((x,k)=>`<div class="rw${w+k===st.sel?' sel':''}${x.s==='x'?' dn':''}${ia}" data-i="${w+k}" style="top:${k*60}px;width:466px;--n0:${k}"><button class="sk ${x.s}" data-i="${w+k}" aria-label="Next status">${lab[x.s]}</button><span class="tt">${esc(x.n)}</span><span class="pl ${x.p}">${x.p}</span></div>`).join('')}</div><div class="scr" style="left:860px;top:132px;height:${K*60}px"><i style="top:${N>K?w/N*100:0}%;height:${Math.min(1,K/Math.max(N,1))*100}%"></i></div>`);
   put('n',ab(28,16,270,letters('TO-DO',autoRec('TO-DO',3),92,5),'height:98px',-3,'ls'));put('sub',ab(36,122,200,'<b style="font-size:19px">Which task?</b>','',-3,'tag hard'));
   put('mt',`<div class="mt"><q><b>Q</b> Are you on top of things?</q><div class="bar"><i style="width:${pc}%"></i></div><span class="pc">${pc.toFixed(1)}%</span><small>${done} of ${N} done</small></div>`);
   put('h',`<div class="hint" style="left:34px;top:584px"><span><kbd>Wheel</kbd>Scroll</span><span><kbd>Q E</kbd>Sort</span><span><kbd>Tag</kbd>Next status</span></div>`);return 6e4},
  on(el,o,st,re,ui){ui(['Listed','Status','Priority'].map((t,k)=>`<button class="tab" data-s="${k}" style="left:${[392,548,708][k]}px;top:56px">${t}</button>`).join(''));
   el.addEventListener('click',e=>{const t=e.target.closest('.tab');if(t){st.so=+t.dataset.s;st.an=0;re();return}
    const b=e.target.closest('.sk');if(b){const x=st.L[+b.dataset.i],z=store.get('uw2:ts',{});z[x.n]={n:'d',d:'x',x:'n'}[x.s];store.set('uw2:ts',z);st.sel=+b.dataset.i;re();return}
    const r=e.target.closest('.rw');if(r){st.sel=+r.dataset.i;re()}});
   listNav(el,st,re,e=>{if(e.key==='q'||e.key==='Q'){st.so=(st.so+2)%3;st.an=0;re()}else if(e.key==='e'||e.key==='E'){st.so=((st.so||0)+1)%3;st.an=0;re()}})}},
 courses:{W:880,H:620,o:{list:''},f:[['list','Units','textarea']],ph:{list:'ENG1005 | Engineering mathematics | 3 | notes'},bg:'k',seed:21,
  back:()=>'',art:()=>'<polygon points="500,0 880,0 880,620 340,620" fill="var(--i)"/><polygon points="500,0 530,0 370,620 340,620" fill="var(--w)"/>',
  async tick(put,o,el,st){
   let L=parseU(o.list);if(!L.length)L=parseU(await text('units.txt'));if(!L.length)L=parseU(UNITS);
   st.L=L;st.sel=Math.max(0,Math.min(st.sel||0,L.length-1));const K=6,w=WIN(st.sel,L.length,K),hs=store.get('uw2:hearts',{}),ia=st.an?'':' ia';st.an=1;
   put('rows',`<div style="position:absolute;left:34px;top:122px">${L.slice(w,w+K).map((x,k)=>`<div class="cf${w+k===st.sel?' sel':''}${ia}" data-i="${w+k}" style="top:${k*82}px;left:${(k%3)*22}px;--n0:${k}"><span class="a">${esc(x.c)}</span><span class="b">${esc(x.n)}</span><span class="r"><small>DUE</small>${x.d}</span></div>`).join('')}</div>`);
   const u=L[st.sel],h=hs[u.c]||0;
   put('n',ab(30,14,330,letters('UNITS',autoRec('UNITS',5),84,7),'height:92px',-3,'ls'));
   put('dn',ab(530,34,320,letters(u.c.toUpperCase(),autoRec(u.c,7),68,9),'height:80px',-3,'ls'));
   put('dnn',ab(536,128,310,`<b style="font-size:26px">${esc(u.n)}</b>`,'',-2,'tag hard'));
   put('hr',`<div class="ht" style="left:538px;top:214px">${Array.from({length:10},(_,k)=>`<button data-h="${k+1}" class="${k<h?'on':''}" aria-label="${k+1} of 10 hearts">${HEART}</button>`).join('')}</div>`);
   put('hl',ab(540,252,300,'<span style="font-size:18px;color:var(--ON)">Hearts: how far through the unit</span>'));
   put('ds',`<div class="ds" style="left:530px;top:318px;width:330px;min-height:170px">${esc(u.t||'Add notes as the fourth part of this unit\u2019s line in the cog.')}</div>`);
   put('h',`<div class="hint" style="left:34px;top:582px"><span><kbd>Wheel</kbd>Scroll</span><span><kbd>Heart</kbd>Progress</span></div>`);return 6e5},
  on(el,o,st,re,ui){el.addEventListener('click',e=>{const h=e.target.closest('.ht button');if(h){const u=st.L[st.sel],z=store.get('uw2:hearts',{}),v=+h.dataset.h;z[u.c]=z[u.c]===v?v-1:v;store.set('uw2:hearts',z);re();return}const r=e.target.closest('.cf');if(r){st.sel=+r.dataset.i;re()}});listNav(el,st,re)}},
 stats:{W:880,H:600,o:{list:''},f:[['list','Skills','textarea']],ph:{list:'Maths | 3'},bg:'k',seed:33,
  back:()=>'',art:()=>`<polygon points="${star(440,328,5,250,112)}" fill="var(--d)"/><polygon points="${star(440,328,5,226,102)}" fill="none" stroke="var(--m)" stroke-width="3"/>`,
  async tick(put,o,el,st){
   let L=parseS(o.list);if(!L.length)L=parseS(await text('skills.txt'));if(!L.length)L=parseS(SKILLS);
   const lv=store.get('uw2:skills',{});L=L.map(x=>({...x,v:Math.max(0,Math.min(5,lv[x.n]??x.v))}));st.L=L;
   const n=L.length,cx=440,cy=328,R=180,WD=['Rookie','Learning','Capable','Skilled','Sharp','Ace'],pt=(k,r)=>{const a=k*2*Math.PI/n;return[cx+r*Math.sin(a),cy-r*Math.cos(a)]},ring=r=>Array.from({length:n},(_,k)=>pt(k,r).map(q=>q.toFixed(1)).join(',')).join(' ');
   put('ra',`<svg viewBox="0 0 880 600" style="position:absolute;inset:0;pointer-events:none">${[1,2,3,4,5].map(r=>`<polygon points="${ring(R*r/5)}" fill="none" stroke="var(--m)" stroke-width="${r===5?5:2}" opacity="${r===5?1:.55}"/>`).join('')}${Array.from({length:n},(_,k)=>`<path d="M${cx} ${cy}L${pt(k,R).map(q=>q.toFixed(1)).join(' ')}" stroke="var(--m)" stroke-width="2"/>`).join('')}<polygon points="${L.map((x,k)=>pt(k,Math.max(10,R*x.v/5)).map(q=>q.toFixed(1)).join(',')).join(' ')}" fill="var(--HOT)" fill-opacity=".88" stroke="var(--w)" stroke-width="5" stroke-linejoin="bevel"/></svg>`);
   put('lb',L.map((x,k)=>{const a=k*2*Math.PI/n,s=Math.sin(a),[px,py]=pt(k,R+40),al=s>.3?'left':s<-.3?'right':'center',lx=al==='left'?px:al==='right'?px-220:px-110;return`<div class="sl" data-n="${esc(x.n)}" style="left:${lx}px;top:${py-34}px;width:220px;text-align:${al}"><b>${esc(x.n)}</b><i>${x.v}</i><small>${WD[x.v]}</small></div>`}).join(''));
   put('n',ab(30,14,330,letters('STATS',autoRec('STATS',2),84,4),'height:92px',-3,'ls'));
   put('h',`<div class="hint" style="left:34px;top:566px"><span><kbd>Click</kbd>Level up</span><span><kbd>Shift</kbd>Level down</span></div>`);return 6e5},
  on(el,o,st,re){el.addEventListener('click',e=>{const s=e.target.closest('.sl');if(!s)return;const x=st.L.find(q=>q.n===s.dataset.n),z=store.get('uw2:skills',{});z[x.n]=e.shiftKey?Math.max(0,x.v-1):(x.v+1)%6;store.set('uw2:skills',z);re()})}},
 menu:{W:480,H:600,o:{list:''},f:[['list','Links','textarea']],ph:{list:'Moodle | https://learning.monash.edu | Unit pages'},bg:'k',seed:44,
  back:()=>'',art:()=>rays(480,300,20,'var(--i)','m'+uid++,'250,0 480,0 480,620 340,620'),
  async tick(put,o,el,st){
   let L=parseM(o.list);if(!L.length)L=parseM(await text('menu.txt'));if(!L.length)L=parseM(MENU);const N=L.length,ia=st.an?'':' ia';st.an=1;
   put('mn',L.map((x,k)=>{const px=Math.max(30,Math.min(50,Math.floor(300/(Math.max(x.n.length,4)*.8)))),left=26+Math.round(46*Math.sin(N>1?k/(N-1)*Math.PI:0)),lk=x.u&&x.u!=='#'?(x.u[0]==='#'?` href="${esc(x.u)}"`:` href="${esc(x.u)}" target="_blank" rel="noopener"`):' tabindex="0"';return`<a class="mn${ia}" data-d="${esc(x.d)}"${lk} style="left:${left}px;top:${134+k*(Math.min(76,400/N))}px;--n0:${k}">${letters(x.n,autoRec(x.n,k),px,k+3)}</a>`}).join(''));
   put('n',ab(30,14,330,letters('MENU',autoRec('MENU',6),84,2),'height:92px',-3,'ls'));put('md','<div class="mdes" style="left:36px;top:566px">Pick a page</div>');return 6e5},
  on(el){const d=a=>{const t=el.querySelector('.mdes');if(t)t.textContent=a?a.dataset.d||a.textContent:'Pick a page'};el.addEventListener('mouseover',e=>d(e.target.closest('.mn')));el.addEventListener('focusin',e=>d(e.target.closest('.mn')))}}};

@@NEW@@
/* Section headers. Any other text works too: ?w=header&text=Lab+notes&jp=実験 */
const HD={
 todo:{t:'TO-Do LiST',jp:'やること',ic:'todo',sw:840,seed:77,msg:'まだ終わらない',r:[['A','W',-5,1.05],['M','w',4,1],['B','n',0,.8],['T','i',5,1.1],['D','w',-6,.8],,['A','w',3,1.15],['P','h',-6,1.1],['B','w',4,1],['T','W',6,1.12]]},
 courses:{t:'COuRSES',jp:'履修科目',ic:'course',sw:800,seed:4242,msg:'第1学期 開始',r:[['D','w',-6,1.1],['A','i',5,1.1],['B','w',-3,1],['T','W',6,1.12],['A','w',-4,1.15],['M','p',4,.95],['B','w',7,1.08]]},
 schedule:{t:'SCHEDuLE',jp:'時間割',ic:'clock',sw:860,seed:909,msg:'遅刻しますか?',r:[['A','w',5,1.12],['T','p',-5,1.15],['B','w',3,1],['M','W',-5,.92],['A','w',4,1.12],['P','w',-4,1.15],['D','i',5,1],['B','w',-5,1.05]]},
 database:{t:'DATaBASE',jp:'データベース',ic:'db',seed:31,r:[['B','i',-5,1],['A','w',4,1.15],['T','W',-4,1.15],['D','w',5,.9],['M','w',-4,.9],['A','p',5,1.05],['B','w',-6,1.05],['A','w',4,1.15]]},
 reminders:{t:'ReMiNDERS',jp:'忘れるな',ic:'bell',seed:555,r:[['A','w',-5,1.15],['T','p',5,1.1],['B','w',-3,1],['A','W',6,1],['D','w',-4,.95],['A','w',3,1.12],['M','i',-6,.88],['T','w',4,1.15],['B','w',7,1.05]]},
 goals:{t:'GOaLS',jp:'目標',ic:'star',sw:560,seed:1212,r:[['D','w',-6,1.05],['A','p',5,1.1],['T','w',-4,1.25],['B','i',4,1],['A','w',7,1.15]]}};
const sil=(k,x,y,s,r)=>`<g class="pop ic"><g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><g stroke="var(--i)" stroke-width="20" fill="var(--i)" transform="translate(5 5)">${IC[k]}</g><g stroke="var(--w)" stroke-width="13" fill="var(--w)">${IC[k]}</g><g fill="var(--k)">${IC[k]}</g></g></g>`;
function headerDef(id){
 const h=HD[id]||{t:id,jp:P.get('jp')||'',ic:'star',seed:id.length*37+5},wide=!!h.msg,sw=h.sw||650,V=wide?1400:760;
 const po=`30,74 ${sw*.34},44 ${sw*.36},58 ${sw},30 ${sw-24},104 ${sw+26},98 ${sw-34},190 ${sw*.55},198 ${sw*.53},186 52,212 70,150 22,158`;
 return{W:V,H:240,o:{},f:[],seed:h.seed,head:1,back:()=>'',art:()=>{const u='s'+uid++;return'<g class="sh">'+shards(sw*.55,120,wide?34:22,wide?-9:-17,wide?9:17,V*.25,V*(wide?.62:.55),u)+shards(130,120,9,155,210,40,95,u+'z')+'</g>'+`<g class="slab"><polygon class="un" points="${po}" fill="var(--i)" transform="translate(12 13)"/><polygon class="ed" points="${po}" fill="var(--w)" transform="translate(-5 -5)"/><polygon points="${po}" fill="var(--k)"/></g>`+
  (wide?`<path d="M${sw+60} 206H1300l14-14h70M${sw+130} 40h180l10 10h150" stroke="var(--p)" stroke-width="2" fill="none"/><g class="dt">${dots(1130,128,16,7,13,'var(--p)')}</g><g class="dt2">${bars(1180,24,20,14,'var(--BR)')}</g><g class="pop"><g transform="translate(1010 56) skewX(-9)"><rect x="6" y="6" width="190" height="78" fill="var(--k)"/><rect width="190" height="78" fill="var(--q)" stroke="var(--k)" stroke-width="2"/><rect x="3" y="3" width="184" height="17" fill="var(--i)"/><rect x="171" y="5" width="13" height="13" fill="var(--q)"/><path d="M174 8l7 7m0-7l-7 7" stroke="var(--BX)" stroke-width="2"/>${T(8,16,13,'var(--ON)',id+'.exe')}${T(14,45,22,'var(--BX)',h.msg)}<rect x="124" y="54" width="54" height="16" fill="none" stroke="var(--BX)" stroke-width="2"/>${T(141,67,13,'var(--BX)','OK')}</g></g>`:`<g class="dt">${dots(620,176,9,4,12,'var(--p)')}</g>`)+sil(h.ic,wide?26:14,62,wide?1.08:.98,-9)},
  tick(put){put('n',ab(wide?172:146,58,sw-(wide?215:176),letters(h.t,h.r||autoRec(h.t,h.t.length),wide?104:90,h.seed%50),'height:134px',-2,'ls').replace('data-m','data-x="1.12" data-m'));
   if(h.jp)put('jp',ab(sw-250+(wide?0:10),194,240,esc(h.jp),'font-size:26px;letter-spacing:.14em;color:var(--TK);background:var(--TB)',-2,'tag'));return 0}}}

const COG='@@COG@@';
const X='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>';
/* Settings are remembered on this device. The copied link carries them everywhere else. */
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const ALL='uw2:theme',MODE='uw2:mode',live=new Set(),modeLive=new Set();
/* day, night, or auto (day from 7am to 7pm, Melbourne time) */
const mode=()=>{const m=P.get('mode')||store.get(MODE,'auto');return RGN[m]?m:'auto'};
const isDay=()=>{const m=mode();return m==='auto'?(h=>h>=7&&h<19)(+fmt({hour:'numeric',hourCycle:'h23'})):m==='day'};
const pal=t=>TH[t][isDay()?2:1];
function setMode(m,from){if(!from)store.set(MODE,m);modeLive.forEach(f=>f())}
let was=isDay();setInterval(()=>{if(isDay()!==was){was=isDay();modeLive.forEach(f=>f())}},3e4);
function setAll(t,from){if(!TH[t])return;if(!from)store.set(ALL,t);live.forEach(f=>f(t));document.querySelectorAll('.pick').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t))}
addEventListener('storage',e=>{if(e.key===ALL)setAll(store.get(ALL),1);if(e.key===MODE)setMode(0,1)});
@@PLACE@@
let VA=1.5;const vasp=(box,solo)=>solo?innerWidth/innerHeight:(box.clientWidth&&box.clientHeight?box.clientWidth/box.clientHeight:880/600);
function mount(box,n,link,given,key,solo){
 VA=vasp(box,solo);
 const D=n==='header'?headerDef(link.text||link.h||'todo'):W[n],o={theme:'sakura',sync:'1',...D.o,...given,...store.get(key,{})};
 if(o.sync!=='0'){const a=store.get(ALL);if(TH[a])o.theme=a}if(!TH[o.theme])o.theme='sakura';
 const s=document.createElement('div');s.className='s'+(solo?' solo':'')+(D.v2?' v2':'');if(D.v2)view2(box.clientWidth,box.clientHeight,D);s.dataset.w=n;sd=D.seed;
 const vb='0 0 '+(D.W>800&&!D.head?'440 290':D.W+' '+D.H),bq=D.back(o),bi=bq.indexOf('<g class="sh">'),bk=bi<0?[bq,'']:[bq.slice(0,bi),bq.slice(bi)];
 s.innerHTML=`<svg viewBox="${vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${D.bg?`<rect x="-2000" y="-2000" width="5000" height="5000" fill="var(--sky,var(--${D.bg}))"/>`:''}${bk[0]}</svg>${D.bg&&!D.flat?`<div class="wipe${D.bg==='i'?' alt':''}"></div>`:''}${bk[1]?`<svg viewBox="${vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${bk[1]}</svg>`:''}<div class="fr" style="width:${D.W}px;height:${D.H}px"><svg viewBox="0 0 ${D.W} ${D.H}" aria-hidden="true">${D.art(o)}</svg></div>
 <div class="set" hidden>@@SHAT@@<div class="sh2"><span class="fl">${pt("SETTINGS",autoRec("SETTINGS",9),28,9)}</span> <small>設定</small></div><div class="ths" role="group" aria-label="Theme">${Object.entries(TH).map(([k,t])=>`<button class="th" data-t="${k}" aria-label="${t[0]}" style="${swatch(t)}"></button>`).join('')}</div>
 <div class="lst"><label class="f"><input type="checkbox" class="sy"><i class="alt"></i><span class="fl">${pt("Change every widget",autoRec("Change every widget",5),19,41)}</span></label><div class="f opt"><span class="fl">${pt("Appearance",autoRec("Appearance",5),19,41)}</span><div class="pk"><button class="pa" data-s="-1" aria-label="Previous option"></button><b class="pv"></b><button class="pa" data-s="1" aria-label="Next option"></button></div></div>${D.f.length?'<div class="gap"></div>'+D.f.map(([k,l,t])=>typeof t==='object'?optRow(k,l):`<label class="f${t==='textarea'?' ta':''}"><span class="fl">${pt(l,autoRec(l,k.length+2),19,k.length*7+3)}</span>${typeof t==='object'?`<select data-k="${k}">${Object.entries(t).map(([v,x])=>`<option value="${v}">${x}</option>`).join('')}</select>`:t==='textarea'?`<textarea data-k="${k}" rows="4" placeholder="${(D.ph||{})[k]||'2027-02-22 O Week'}"></textarea>`:`<input data-k="${k}" type="${t}"${t==='file'?' accept=".txt"':''}${t==='number'?' min="1" max="180"':''}>${t==='checkbox'?'<i class="alt"></i>':''}`}</label>`).join(''):''}</div><div class="gap"></div><div class="md" role="group" aria-label="Light or dark">${[['day','明 LIGHT'],['night','暗 DARK'],['auto','AUTO']].map(([m,l])=>`<button data-m="${m}">${l.includes(' ')?`<span class="jp">${l.split(' ')[0]}</span>`:''}<span class="fl">${pt(l.split(' ').pop(),autoRec(l,m.length+4),17,m.length*5+2)}</span></button>`).join('')}</div><div class="msg" aria-live="polite"></div><button class="act go copy">${pt("COPY LINK",autoRec("COPY LINK",6),17,17)}</button></div><button class="cog" aria-label="Settings" aria-expanded="false">${COG}</button>`;
 box.replaceChildren(s);
 if(!solo)uniq(s);
 const q=x=>s.querySelector(x),fr=q('.fr'),set=q('.set'),cog=q('.cog'),msg=q('.msg'),slots={};
 const size=()=>{const k=D.vw?Math.min(s.clientWidth/D.vw,s.clientHeight/D.vh):Math.min(s.clientWidth/D.W,s.clientHeight/D.H)*(D.head?.9:.95);fr.style.transform=`scale(${k}) translate(-50%,-50%)`;fr.style.setProperty('--kx',Math.max(0,s.clientWidth/k/2-440-26)+'px');if(D.v2){fr.style.setProperty('--ex',Math.max(0,(s.clientWidth/k-D.W)/2)+'px');fr.style.setProperty('--ey',Math.max(0,(s.clientHeight/k-D.H)/2)+'px');s.fitSet&&s.fitSet()}};
 /* a widget that was hidden (the other tab of the gallery) measured everything as 0, so measure again when it shows */
 let shown=s.clientWidth>0;new ResizeObserver(()=>{size();const v=s.clientWidth>0;if(v&&!shown){s._wake&&s._wake();refit()}shown=v}).observe(s);size();
 if(n==='calendar'){hold(s);const want=()=>vasp(box,solo)*600/.95,built=want();let tm;const rs=()=>{clearTimeout(tm);tm=setTimeout(()=>{if(!s.isConnected){removeEventListener('resize',rs);return}if(Math.abs(want()-built)>.25&&(want()>1.5||built>1.5)){removeEventListener('resize',rs);mount(box,n,link,given,key,solo)}},250)};addEventListener('resize',rs)}
 const refit=()=>fr.querySelectorAll('.ab').forEach(fit);
 /* a timed redraw (every second on the clocks) keeps the elements and changes only what differs. Swapping them for copies made whatever sat under the mouse play its hover again, every second */
 let soft=0;const frag=h=>{const t=document.createElement('template');t.innerHTML=h;return t.content};
 const patch=(L,a,b)=>{const A=[...a.childNodes],B=[...b.childNodes],N=[...L.childNodes];if(A.length!==B.length||N.length!==A.length)return L.replaceChildren(...B.map(n=>document.importNode(n,true)));
  B.forEach((y,k)=>{const x=A[k],l=N[k];if(x.isEqualNode(y))return;if(x.nodeName!==y.nodeName||l.nodeName!==y.nodeName)return l.replaceWith(document.importNode(y,true));if(y.nodeType!==1){l.nodeValue=y.nodeValue;return}
   for(const n of new Set([...x.getAttributeNames(),...y.getAttributeNames()]))if(x.getAttribute(n)!==y.getAttribute(n))y.hasAttribute(n)?l.setAttribute(n,y.getAttribute(n)):l.removeAttribute(n);patch(l,x,y)})};
 const put=(id,h)=>{const z=slots[id]||(slots[id]={el:fr.insertBefore(document.createElement('div'),fr.querySelector('.hit'))});if(z.h===h)return;const old=z.h?[...z.el.querySelectorAll('.l')].map(x=>x.textContent):null;if(soft&&z.h)patch(z.el,frag(z.h),frag(h));else z.el.innerHTML=h;z.h=h;if(old&&old.length)z.el.querySelectorAll('.l').forEach((x,k)=>x.style.animation=old[k]===x.textContent?'none':'tick .16s cubic-bezier(.2,1.7,.4,1)');z.el.querySelectorAll('.ab').forEach(fit)};
 /* a piece that tilts or grows on hover can slide out from under the mouse at its edge, let go, fall back and be grabbed again, many times a second. While it is hovered, an invisible plate stays where it was at rest */
 s.addEventListener('pointerover',e=>{for(let x=e.target;x&&x!==s;x=x.parentElement){if(!(x instanceof HTMLElement)||x._hk)continue;const A=x.getAnimations().filter(a=>['scale','rotate','translate'].includes(a.transitionProperty));if(!A.length)continue;x._hk=1;
  const c=getComputedStyle(x),v=[{},{}];for(const p of['scale','rotate','translate']){const a=A.find(a=>a.transitionProperty===p),f=a&&a.effect.getKeyframes();v[0][p]=f?f[0][p]:c[p];v[1][p]=f?f[f.length-1][p]:c[p]}
  /* everything the piece covers at rest, letters that stick out included, seen from the piece at each step of its move */
  const n=q=>[...(q.translate==='none'?[0]:q.translate.split(' ').map(parseFloat)),0].slice(0,2).concat(parseFloat(q.rotate)||0,q.scale==='none'?1:parseFloat(q.scale)),a0=n(v[0]),a1=n(v[1]),m=u=>{const[tx,ty,r,z]=a0.map((q,i)=>q+(a1[i]-q)*u);return new DOMMatrix().translate(tx,ty).rotate(r).scale(z)},X=new DOMMatrix(c.transform==='none'?'':c.transform),o=c.transformOrigin.split(' ').map(parseFloat),W=x.offsetWidth,H=x.offsetHeight;
  const R=x.getBoundingClientRect(),k=fr.getBoundingClientRect().width/D.W||1,th=(a0[2]*Math.PI/180)+Math.atan2(X.b,X.a),co=Math.cos(th),si=Math.sin(th),z=co*co-si*si,h=[0,0,0,0];if(z>.3)for(const y of x.querySelectorAll('*')){const c=getComputedStyle(y);if(c.pointerEvents==='none'||c.display==='none')continue;const r=y.getBoundingClientRect();if(!r.width)continue;const dx=(r.left+r.right-R.left-R.right)/2/k,dy=(r.top+r.bottom-R.top-R.bottom)/2/k,A=Math.abs(si),w=(r.width*co-r.height*A)/z/k/2,H2=(r.height*co-r.width*A)/z/k/2,lx=dx*co+dy*si,ly=dy*co-dx*si;
   [H2-ly-H/2,lx+w-W/2,ly+H2-H/2,w-lx-W/2].forEach((d,i)=>{h[i]=Math.max(h[i],d)})}
  /* a clip-path would cut the plate off too. A mask of the same shape looks the same and leaves the mouse alone */
  const cp=/^polygon\((.+)\)$/.exec(c.clipPath),pp=cp&&cp[1].split(',').map(q=>q.trim().split(' '));if(pp&&pp.every(q=>q.length===2&&q.every(n=>(n.endsWith('%')||parseFloat(n)===0)&&parseFloat(n)>=0&&parseFloat(n)<=100))){x.style.clipPath='none';x.style.mask=`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'><path d='M${pp.map(q=>q.map(parseFloat).join(' ')).join('L')}Z'/></svg>`)}") 0 0/100% 100% no-repeat`}
  const g=[0,0,0,0];for(const u of[0,.25,.5,.75,1,1.12]){const P=X.inverse().multiply(m(u).inverse()).multiply(m(0)).multiply(X);for(const[px,py]of[[-h[3],-h[0]],[W+h[1],-h[0]],[W+h[1],H+h[2]],[-h[3],H+h[2]]]){const q=P.transformPoint({x:px-o[0],y:py-o[1]}),X1=q.x+o[0],Y1=q.y+o[1];g[0]=Math.max(g[0],-Y1);g[1]=Math.max(g[1],X1-W);g[2]=Math.max(g[2],Y1-H);g[3]=Math.max(g[3],-X1)}}
  if(!g.every(isFinite))continue;x.style.setProperty('--hk',g.map(d=>-Math.min(44,d+2).toFixed(1)+'px').join(' '));
  const free=q=>['none','normal'].includes(getComputedStyle(x,q).content);if(free('::after'))x.classList.add('hka');else if(free('::before'))x.classList.add('hkb')}});
 const st={i:0};if(D.on)D.on(s,o,st,()=>run&&run(),h=>fr.insertAdjacentHTML('beforeend',h));
 const fg=q('.fut'),rm=q('.room');if(fg){const K=FP.D.length,NL=FP.n.length,ps=FP.n.map((_,l)=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('class',l<NL-2?'fa':'fe');return fg.appendChild(p)});
  const draw=t=>{t=Math.max(0,Math.min(K-1,t));const i=Math.min(K-2,Math.floor(t)),u=t-i,A=FP.D[i],B=FP.D[i+1];let o=0;
   const pr=t/(K-1),tip=64*Math.pow(Math.max(0,pr-.12)/.88,.8)*Math.PI/180,cs=Math.cos(tip),sn=Math.sin(tip);
   for(let l=0;l<NL;l++){let d='',P=[],cx=0,cy=0;for(let k=0;k<FP.n[l];k++,o+=2){const x=(A[o]+(B[o]-A[o])*u)/10,y=(A[o+1]+(B[o+1]-A[o+1])*u)/10;P.push(x,y);cx+=x;cy+=y}
    if(l===43){const n=FP.n[l];cx/=n;cy/=n;for(let k=0;k<n;k++){const x=P[2*k]-cx,y=P[2*k+1]-cy;P[2*k]=cx+x*cs-y*sn;P[2*k+1]=cy+x*sn+y*cs}}
    for(let k=0;k<FP.n[l];k++)d+=(k?'L':'M')+P[2*k].toFixed(2)+','+P[2*k+1].toFixed(2);ps[l].setAttribute('d',d+'Z')}};
  const FX=0,FY=100,FS=1.52,SX=-50-1.2*Math.max(0,Math.min(1400,Math.max(0,Math.round((VA*600/.95-880)/2)+(VA*600/.95>900?60:0)))-84),rest=()=>{fg.setAttribute('transform',`translate(${FX+SX} ${FY}) scale(${FS})`);rm.setAttribute('transform','translate(-300 -20) scale(.75)')};
  let T=0,Tg=0,H=0,Hg=0,raf=0,t0=0,tl=0;const ez=x=>x*x*(3-2*x)*.75+x*.25;
  const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let lt=-1;
  const frame=now=>{if(!s.isConnected){raf=0;return}if(s._zz){tl=now;raf=requestAnimationFrame(frame);return}const dt=Math.max(0,Math.min(.05,(now-tl)/1000||0));tl=now;const sec=(now-t0)/1000;
   T+=Math.sign(Tg-T)*Math.min(Math.abs(Tg-T),dt/(Tg>T?.55:.42));H+=(Hg-H)*Math.min(1,dt*5);
   const A=calm?0:.5+.5*H,e=ez(T);if(T!==lt||T===0&&lt!==0){draw(e*(K-1));lt=T}
   fg.setAttribute('transform','translate('+(FX+SX*(1-e)+Math.sin(sec*1.7)*5*A)+' '+(FY+Math.sin(sec*2.3)*8*A)+') rotate('+(Math.sin(sec*1.3)*2*A)+' 250 250) scale('+FS+') translate(200 230) scale('+(1+.22*e)+') translate(-200 -230)');
   rm.setAttribute('transform','translate('+(-300-70*H+Math.sin(sec*.9)*26*A)+' '+(-20-14*H+Math.cos(sec*.7)*14*A)+') scale('+(.75+.1*H+Math.sin(sec*.6)*.012*A)+')');
   raf=requestAnimationFrame(frame)};
  const go=v=>{Tg=v;Hg=v;if(!raf){t0=tl=performance.now();raf=requestAnimationFrame(frame)}};
  draw(0);rest();if(!calm){t0=tl=performance.now();raf=requestAnimationFrame(frame)}s.addEventListener('mouseenter',()=>go(1));s.addEventListener('mouseleave',()=>go(0))}
 NAP(s);let timer,run;const start=async()=>{clearInterval(timer);if(D.init){fr.querySelectorAll('.act,.hit').forEach(b=>(b.className==='hit'?b:b.parentNode).remove());run=D.init(put,o,s)}else run=()=>D.tick(put,o,s,st);if(!run)return;const ms=D.init?(run(),D.tick()):await run();DRESS.on(s,n,o);LIVE.still(s);s._wake=()=>{soft=1;try{run()}finally{soft=0}};if(ms)timer=setInterval(()=>{if(s._zz)return;soft=1;try{run()}finally{soft=0}},ms)};
 let seen=0;const nth=live.size;const paint=t=>{if(!seen||matchMedia('(prefers-reduced-motion:reduce)').matches){seen=1;return dye(t)}if(D.head){dye(t);fr.style.display='none';fr.offsetWidth;fr.style.display='';return}s.querySelectorAll('.cut').forEach(c=>c.remove());const c=document.createElement('div'),d=nth%8*28;c.className='cut';c.style.setProperty('--ca',pal(t).HOT);c.style.setProperty('--cd',d+'ms');s.append(c);o.theme=t;setTimeout(()=>dye(t),d+180);setTimeout(()=>c.remove(),d+420)};
 const dye=t=>{o.theme=t;s.dataset.theme=t;const v=pal(t);(s._pk||[]).forEach(k=>{if(!(k in v))s.style.removeProperty('--'+k)});s._pk=Object.keys(v);for(const k in v)s.style.setProperty('--'+k,v[k]);s.dataset.day=isDay()?1:0;s.querySelector('.md').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode()));s.querySelector('.pv').innerHTML=RG(mode());PKU(s);s.querySelectorAll('.th').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));DRESS.dye(s);LIVE.still(s)};
 const save=()=>store.set(key,o),follow=t=>{if(o.sync!=='0')paint(t)};live.add(follow);modeLive.add(()=>paint(o.theme));
 let snap=null;
 const open=v=>{if(!v&&s._remount){const f=s._remount;s._remount=0;return f()}if(v)snap={o:JSON.stringify(o),mode:store.get(MODE,'auto'),all:store.get(ALL)};set.hidden=!v;fr.inert=v;if(v&&s.fitSet)s.fitSet();cog.innerHTML=v?X:COG;cog.setAttribute('aria-expanded',v);cog.setAttribute('aria-label',v?'Close settings':'Settings')};
 const cancel=()=>{if(snap){const p=JSON.parse(snap.o);for(const k in o)delete o[k];Object.assign(o,p);save();
  if(store.get(MODE,'auto')!==snap.mode){store.set(MODE,snap.mode);setMode(snap.mode,1)}
  if(snap.all&&store.get(ALL)!==snap.all){store.set(ALL,snap.all);setAll(snap.all,1)}
  sy.checked=o.sync!=='0';s.querySelectorAll('[data-k]').forEach(i=>{if(i.type==='checkbox')i.checked=o[i.dataset.k]==='1';else if(i.type!=='file')i.value=o[i.dataset.k]});
  paint(o.theme);start()}open(false)};
 cog.onclick=()=>open(set.hidden);s.onkeydown=e=>{if(e.key==='Escape'&&!set.hidden){open(false);cog.focus()}};
 s.querySelectorAll('.th').forEach(b=>b.onclick=()=>{if(o.sync!=='0')setAll(b.dataset.t);else paint(b.dataset.t);save()});
 s.querySelectorAll('.md button').forEach(b=>b.onclick=()=>setMode(b.dataset.m));
 s.querySelectorAll('.pk:not(.pko)').forEach(k=>k.onclick=e=>{const r=k.getBoundingClientRect(),d=e.clientX<r.left+r.width/2?-1:1,M=['auto','day','night'],n=M.indexOf(mode())+d;if(n<0||n>2)return;setMode(M[n]);PKU(s);const v=s.querySelector('.pv');v.innerHTML=RG(mode());v.classList.remove('flip');void v.offsetWidth;v.classList.add('flip')});
 if(D.v2)wireV2(s,D,o,()=>{save();start()},k=>{save();mount(box,n,link,given,key,solo)});const sy=q('.sy');sy.checked=o.sync!=='0';sy.onchange=()=>{o.sync=sy.checked?'1':'0';if(sy.checked)setAll(o.theme);save()};
 s.querySelectorAll('input[data-k],textarea[data-k],select[data-k]').forEach(i=>{const k=i.dataset.k;if(i.type==='checkbox')i.checked=o[k]==='1';else if(i.type!=='file')i.value=o[k];
  i.onchange=async()=>{msg.textContent='';
   if(i.type==='checkbox')o[k]=i.checked?'1':'0';
   else if(i.type==='number'){o[k]=String(Math.min(180,Math.max(1,Math.round(+i.value)||+D.o[k])));i.value=o[k]}
   else if(k==='place'){if(!i.value.trim())return;msg.textContent='Finding it';
    try{const f=await findPlace(i.value.trim());if(!f){msg.textContent='Couldn\u2019t find that place. Check the spelling.';return}
     o.place=f.name;o.lat=String(f.latitude);o.lon=String(f.longitude);i.value=f.name;msg.textContent=''}
    catch(e){msg.textContent='Couldn\u2019t look that up. Try again when you\u2019re online.';return}}
   else o[k]=i.value;save();if(k==='face')return mount(box,n,link,given,key,solo);start()}});
 const cp=q('.copy');cp.onclick=async()=>{const u=new URL(location.href.split(/[?#]/)[0]);u.searchParams.set('w',n);for(const k in link)u.searchParams.set(k,link[k]);u.searchParams.set('theme',o.theme);if(o.sync==='0')u.searchParams.set('sync','0');
  for(const k in D.o)if(k==='face'||o[k]!==D.o[k])u.searchParams.set(k,o[k]);
  try{await navigator.clipboard.writeText(u.href);cp.innerHTML=pt('COPIED',autoRec('COPIED',4),17,4)}catch(e){msg.textContent=u.href}setTimeout(()=>cp.innerHTML=pt('COPY LINK',autoRec('COPY LINK',6),17,17),1500)};
 paint(o.theme);start();document.fonts.ready.then(refit);document.fonts.addEventListener('loadingdone',refit);
}
/* theme tabs plus the sun and moon switch: used on this page, and on its own as ?w=themes */
const TABS=()=>'<div class="tabs" role="group" aria-label="Theme">'+Object.entries(TH).map(([k,t])=>`<button class="pick" data-t="${k}" aria-pressed="false" style="${swatch(t)};--c:#fff">${t[0]}</button>`).join('')+'</div><button class="sm" role="switch" aria-label="Dark mode"><i></i><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5"/><path d="M11 0h2v4h-2zM11 20h2v4h-2zM0 11h4v2H0zM20 11h4v2h-4zM3.200 4.600l1.400-1.400 2.800 2.800-1.400 1.400zM16.600 18l1.400-1.400 2.800 2.800-1.400 1.400zM19.400 3.200l1.400 1.400L18 7.400 16.600 6zM6 16.600L7.400 18l-2.800 2.800-1.400-1.400z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.500 15.500A9.500 9.500 0 0 1 8.500 3.500a9.500 9.500 0 1 0 12 12z"/></svg></button>';
function wireTabs(){const sm=document.querySelector('.sm'),cur=()=>TH[store.get(ALL)]?store.get(ALL):'sakura';
 const f=()=>{const t=cur();document.body.classList.toggle('day',isDay());sm.setAttribute('aria-checked',!isDay());sm.style.setProperty('--now',TH[t][1].i);document.querySelectorAll('.pick').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t))};
 document.querySelectorAll('.pick').forEach(b=>b.onclick=()=>{setAll(b.dataset.t);f()});
 sm.onclick=()=>setMode(isDay()?'night':'day');modeLive.add(f);live.add(f);f()}
const name=P.get('w')==='links'?'menu':P.get('w'),bg=(P.get('bg')||'').replace(/[^0-9a-f]/gi,'');if(bg||window!==top)document.documentElement.style.setProperty('--page',bg?'#'+bg:'transparent');if(window!==top)document.head.insertAdjacentHTML('beforeend','<style>body.day{--page:transparent;color:inherit}</style>');
if(name==='header'||Object.hasOwn(W,name||'')){
 const g=Object.fromEntries(P),link={};for(const k of['h','text','jp'])if(name==='header'&&g[k])link[k]=g[k];
 document.body.style.overflow='hidden';mount(document.body,name,link,g,'uw2:'+location.search,true);
}else if(name==='themes'){
 document.body.innerHTML='<div class="bar">'+TABS()+'</div>';wireTabs();
}else{
 document.body.innerHTML='<main class="gal"><div class="top"><p>Pick a theme for everything. To change one widget, open its cog. Then copy its link, paste it into Notion and choose Embed.</p><div class="vws"><button class="vt" data-v="w" aria-pressed="true">Widgets</button><button class="vt" data-v="p" aria-pressed="false">Page preview</button></div>'+TABS()+'</div><div class="tiles"></div><div class="pgv" hidden><div class="pgh"><b>Page preview</b><span class="ps2"></span><em>Your Notion page in the order of the plan: today at the top, fun at the bottom. The grey boxes are your own Notion content. Hit KEEP on the ones you want. Hit it again to cut one. The clock slot has arrows to flip through the faces, and a second row to flip through the times of day.</em></div><div class="tiles pgt"></div></div></main>';
 const G=document.querySelector('.tiles');
 const LAB={'h:courses':['Header: Courses','Title banner for your units.'],'h:todo':['Header: To-do list','Title banner for the to-do section.'],courses:['Header: Courses','Title banner for your units.'],schedule:['Header: Schedule','Title banner for the timetable.'],database:['Header: Database','Title banner for the database section.'],reminders:['Header: Reminders','Title banner for reminders.'],goals:['Header: Goals','Title banner for goals.'],
 countdown:['Countdown','Days until the next key date. NEXT steps through the others. Click the number for weekdays or hours.'],units:['Units','Point at a unit and she draws its card. Click it to open its page, or MOODLE beside it. SEM 1 and SEM 2 switch semester. Put the links in the cog once.'],weather:['Weather','Weather now, advice and the next three days. MORE for the next hours and today in detail.'],focus:['Focus timer','Study timer. Start, pause, reset, and add or remove 5 minutes.'],calendar:['Calendar','Month grid with today marked, teaching week numbers down the left and the next key dates. Q and E change month, T or the TODAY button jumps back to today. Events come from events.txt or the cog.'],tasks:['To-do list','Click the tag to change status, click a row to select it, scroll the wheel. Q and E change the sort order.'],courses:['Units','Click a unit, then click hearts to show how far through it you are.'],stats:['Stats','Click a skill to level it up, shift-click to level it down.'],menu:['Links','Your uni links at Jose\'s shop. Point at one to see what it opens. Change them in the cog, one per line: name | address | note.'],semester:['Semester tracker','Weeks 1 to 12 of the Monash semester. Point at a week to see its dates.'],map:['Campus map','Monash Clayton. Pick a place, or click any building with a name. Put your own places in the cog once.'],music:['Music','Your Spotify playlist on a record deck. Paste the link in the cog once. Click the record to play or pause.'],roulette:['Break roulette','Spin to pick a break, then START times it. Change the list in the cog.']};
 const add=(n,link,span,r,key,given={})=>{const f=document.createElement('figure');f.className='fg';f.style.gridColumn='span '+span;const t=document.createElement('section');t.className='t';t.setAttribute('aria-label',key);t.style.cssText=`aspect-ratio:${r}`;const L=key.startsWith('clock ')?['Clock: '+({moment:'Time of day',cafe:'Leblanc'}[given.face]||given.face[0].toUpperCase()+given.face.slice(1)),({city:'Her screen starts with Take Your Heart. Click on her for the next program, or beside her to play with it. The time, date, sky, houses, signs, train, crossing and roof answer too.',moment:'A new place for each part of the day. Point at it to go in, then click the people and things.',orbit:'The sky follows the hour. Click the number and Jose catches the twelve hours as stars. Click him and what hangs in the sky too.',blade:'Click the paw and what lies on the board. The food changes with the hour.',cafe:'Click the phone, the television, Sojiro and what stands on the counter.',station:'Point at it to board the train. Click for a tunnel.',shibuya:'Point at it to walk into the crowd. Click to stop time.'}[given.face])||'The time, the part of the day and the date.']:(link.h&&LAB['h:'+link.h])||LAB[key]||[key,''];const c=document.createElement('figcaption');c.innerHTML='<b>'+L[0]+'</b><span>'+L[1]+'</span>';f.append(t,c);G.append(f);mount(t,n,link,given,'uw2:gallery:'+key,false)};
 for(const h of['todo','schedule'])add('header',{h},12,'1556/300',h);
 for(const h of['database','reminders','goals'])add('header',{h},4,'880/300',h);
 for(const f of Object.keys(FACE))add('clock',{},4,'440/290','clock '+f,{face:f});add('countdown',{},4,'440/290','countdown');add('weather',{},4,'440/290','weather');
 add('roulette',{},4,'440/290','roulette');add('calendar',{},8,'880/600','calendar');add('menu',{},4,'480/600','menu');add('units',{},12,'1000/450','units');add('semester',{},12,'880/290','semester');add('map',{},7,'880/600','map');add('music',{},5,'880/290','music');
 const PT=document.querySelector('.pgt'),PV=document.querySelector('.pgv'),sum=document.querySelector('.ps2');let built=0,HOST=PT;
 const getCut=()=>{try{return JSON.parse(store.get('uw2:cut')||'[]')}catch(e){return[]}},setCut=a=>store.set('uw2:cut',JSON.stringify(a));
 const upd=()=>{const f=[...PT.querySelectorAll('.fg')],c=f.filter(x=>x.classList.contains('off'));sum.textContent='Keeping '+(f.length-c.length)+', cutting '+c.length+(c.length?': '+c.map(x=>x.dataset.nm).join(', '):'')};
 const slot=(n,link,span,r,key,given={})=>{const f=document.createElement('figure');f.className='fg';f.dataset.nm=key;f.id='sec-'+key.replace(/ /g,'-');f.style.gridColumn='span '+span;const t=document.createElement('section');t.className='t';t.setAttribute('aria-label',key);t.style.cssText='aspect-ratio:'+r;const L=key==='clock'?['Clock','One clock is enough. Flip through the faces.']:key.endsWith(' banner')?['Banner: '+key.split(' ')[0],'']:(link.h&&LAB['h:'+link.h])||LAB[key]||[key,''];const c=document.createElement('figcaption');c.className='fc';c.innerHTML='<b>'+L[0]+'</b><span class="kb"></span>';const kb=c.querySelector('.kb');
  if(key==='clock'){const fs=Object.keys(FACE);let i=Math.max(0,fs.indexOf(store.get('uw2:pface')));const nam=()=>{c.querySelector('b').textContent='Clock: '+(W.clock.f.find(q=>q[0]==='face')[2][fs[i]]||fs[i])+', '+(i+1)+'/'+fs.length},go=d=>{i=(i+d+fs.length)%fs.length;store.set('uw2:pface',fs[i]);nam();mount(t,'clock',{},{face:fs[i]},'uw2:gallery:clock '+fs[i],false)};for(const [lb,d] of [['<',-1],['>',1]]){const b=document.createElement('button');b.className='kc';b.textContent=lb;b.setAttribute('aria-label',d<0?'Previous clock face':'Next clock face');b.onclick=()=>go(d);kb.append(b)}nam();
   /* the second row: a pretend time, one for every part of the day. The first stop is the real time */
   const TM=[null,[6,20],[9,30],[12,20],[15,40],[18,30],[21,10],[23,30],[1,40]],tr=document.createElement('div');tr.className='fc ptm';tr.innerHTML='<b></b><span class="kb"></span>';let ti=+store.get('uw2:ptime')||0;if(!TM[ti])ti=0;
   const nt=()=>{const q=TM[ti];tr.querySelector('b').textContent=q?'Time: '+(q[0]%12||12)+':'+String(q[1]).padStart(2,'0')+(q[0]<12?' am':' pm')+', '+ti+'/'+(TM.length-1):'Time: now';nw.setAttribute('aria-pressed',!q)},
    /* only while the preview is open: the other tab keeps the real time */
    ap=on=>{const q=on&&TM[ti];FAKE=q?{s:q[0]*3600+q[1]*60,t:Date.now()}:null},
    st=k=>{ti=k;store.set('uw2:ptime',String(ti));ap(1);nt();go(0);PT.querySelectorAll('.s').forEach(s=>{if(!t.contains(s)&&s._wake)s._wake()})},nw=document.createElement('button');
   for(const[lb,d]of[['<',-1],['>',1]]){const b=document.createElement('button');b.className='kc';b.textContent=lb;b.setAttribute('aria-label',d<0?'Earlier part of the day':'Later part of the day');b.onclick=()=>st((ti+d+TM.length)%TM.length);tr.querySelector('.kb').append(b)}
   nw.className='kc k';nw.textContent='NOW';nw.onclick=()=>st(0);tr.querySelector('.kb').append(nw);PV._time=ap;ap(1);nt();c._row=tr;mount(t,'clock',{},{face:fs[i]},'uw2:gallery:clock '+fs[i],false)}
  else mount(t,n,link,given,'uw2:gallery:'+key,false);
  const k=document.createElement('button');k.className='kc k';k.textContent='KEEP';k.setAttribute('aria-pressed','true');k.onclick=()=>{const cut=f.classList.toggle('off');k.textContent=cut?'CUT':'KEEP';k.setAttribute('aria-pressed',!cut);setCut(getCut().filter(x=>x!==key).concat(cut?[key]:[]));upd()};
  kb.append(k);f.append(t,c);if(c._row)f.append(c._row);HOST.append(f);if(getCut().includes(key)){f.classList.add('off');k.textContent='CUT';k.setAttribute('aria-pressed','false')}};
 const build=()=>{if(built)return;built=1;
  /* the same order as NOTION_PLAN.md: what you need today at the top, the fun things at the bottom */
  const row=(...c)=>c.forEach(([span,...a])=>{const d=document.createElement('div');d.className='pcl';d.style.gridColumn='span '+span;PT.append(d);HOST=d;a.forEach(f=>f());HOST=PT});
  const S=(...a)=>()=>slot(...a),H=(h,r)=>()=>slot('header',{h},12,r||'880/300',h),gap=t=>()=>{const g=document.createElement('p');g.className='pgp';g.textContent=t;HOST.append(g)};
  row([4,S('clock',{},4,'440/290','clock')],[4,S('countdown',{},4,'440/290','countdown')],[4,S('weather',{},4,'440/290','weather')]);
  row([8,H('todo','1556/300'),gap('Your to-do table'),S('semester',{},8,'880/290','semester')],[4,S('menu',{},4,'480/600','menu')]);
  row([12,S('units',{},12,'1000/450','units')]);
  row([8,H('schedule','1556/300'),gap('Your timetable'),S('calendar',{},8,'880/600','calendar')],[4,H('reminders'),gap('Your reminders'),H('goals'),gap('Your goals')]);
  row([8,S('map',{},8,'880/600','map'),S('music',{},8,'880/290','music')],[4,H('database'),gap('Your three database links'),S('roulette',{},4,'440/290','roulette'),gap('Pictures you like')]);upd()};
 const GT=document.querySelector('.tiles:not(.pgt)'),view=v=>{const p=v==='p';if(p)build();if(PV._time)PV._time(p);GT.hidden=p;PV.hidden=!p;document.querySelectorAll('.vt').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));store.set('uw2:view',v)};
 document.querySelectorAll('.vt').forEach(b=>b.onclick=()=>view(b.dataset.v));if(store.get('uw2:view')==='p')view('p');
 wireTabs();
}

/* hover box: each corner sits on a 16-segment circle around its home spot and jumps to a new segment every tick */
(()=>{const T='.cd,.hb,.pad.kd li,.set .f,.md button,.set .copy',N=16;let el=null,tm=0,last=[];
const jig=e=>{const W=e.offsetWidth,Hh=e.offsetHeight,kd=e.matches('.pad.kd li'),st=e.matches('.set .f'),wide=W>Hh*4,r=st?13:kd?13:wide?Math.max(8,Math.min(16,Hh*.5)):Math.max(5,Math.min(12,Math.min(W,Hh)*.24)),rx=st?44:kd?40:wide?r*3.5:r,H=[[0,0],[100,0],[100,100],[0,100]];
H.forEach((c,k)=>{for(const n of 'cd'){let g;do g=Math.floor(Math.random()*N);while(g===last[n+k]);last[n+k]=g;const a=g/N*Math.PI*2;
e.style.setProperty('--'+n+k,`calc(${c[0]}% + ${(Math.cos(a)*rx).toFixed(1)}px) calc(${c[1]}% + ${(Math.sin(a)*r).toFixed(1)}px)`)}})};
document.addEventListener('mouseover',e=>{const t=e.target.closest&&e.target.closest(T);if(t===el)return;clearInterval(tm);if(el)for(const n of 'cd')for(let k=0;k<4;k++)el.style.removeProperty('--'+n+k);el=t;if(t){last=[];jig(t);tm=setInterval(()=>jig(t),165)}});
document.addEventListener('mouseout',e=>{if(!e.relatedTarget&&el){clearInterval(tm);for(const n of 'cd')for(let k=0;k<4;k++)el.style.removeProperty('--'+n+k);el=null}})})();
(()=>{let st=null,a=0,raf=0,wait=0,jt=0;let B=null,TX=50;const J=(m)=>(Math.random()*2-1)*m,shape=()=>{const d=B.firstChild,w=d.offsetWidth,h=d.offsetHeight,y=32,t=TX,T=(x,v)=>[t+x+J(2),v+J(1.3)],c=m=>J(m),P=[T(5,0),T(3,y-15),T(11,y-12),T(4,y-7),T(16,y-1),[w*.5+c(1.2),y-1+c(1)],[w-8+c(1),y-5+c(1)],[w+c(1.2),y+(h-y)*.5+c(1.5)],[w-9+c(1),h-1+c(.8)],[w*.45+c(1.2),h+c(.8)],[1+c(1),h-6+c(1)],[3+c(1),y+7+c(1)],T(-16,y+1),T(-4,y-6),T(-12,y-11),T(0,y-18),T(-6,y-22)];d.style.clipPath='polygon('+P.map(q=>q[0].toFixed(1)+'px '+q[1].toFixed(1)+'px').join(',')+')'};const bub=t=>{if(!B){B=document.createElement('div');B.className='sb';B.innerHTML='<div></div>'}const host=t.closest('.s')||document.body;if(B.parentNode!==host)host.appendChild(B);B.firstChild.textContent=t.dataset.n||'';{const fq=t.closest('.fr'),kk=fq&&fq.offsetWidth?fq.getBoundingClientRect().width/fq.offsetWidth:1.5;B.style.setProperty('--bs',Math.max(.5,Math.min(1,.3+.34*kk)).toFixed(3))}B.style.left='0px';B.style.top='0px';B.classList.remove('on');const r=t.getBoundingClientRect(),w=B.offsetWidth,h=B.offsetHeight,vw=document.documentElement.clientWidth,vh=document.documentElement.clientHeight,cx=r.left+r.width/2;let L=Math.max(10,Math.min(vw-w-12,cx-w/2));TX=Math.max(34,Math.min(w-44,cx-L));B.style.setProperty('--tx',TX+'px');B.style.left=L+'px';B.style.top=Math.min(vh-h-4,r.bottom-4)+'px';shape();clearInterval(jt);jt=setInterval(shape,150);B.offsetWidth;B.classList.add('on')};const stop=()=>{clearInterval(jt);if(B)B.classList.remove('on');clearTimeout(wait);cancelAnimationFrame(raf);if(!st)return;const e=st;st=null;e.style.transition='none';e.style.rotate=(a%72)+'deg';e.offsetWidth;e.style.transition='';e.style.rotate=''};
document.addEventListener('mouseover',e=>{const c=e.target.closest&&e.target.closest('.cd'),t=c&&c.querySelector('.ks');if(t===st)return;stop();if(t){st=t;a=0;bub(t);const go=()=>{a+=.6;t.style.transition='scale .3s cubic-bezier(.25,1.25,.4,1)';t.style.rotate=a+'deg';raf=requestAnimationFrame(go)};go()}});
document.addEventListener('mouseout',e=>{const c=e.target.closest&&e.target.closest('.cd');if(!e.relatedTarget||(c&&st&&c.contains(st)&&!c.contains(e.relatedTarget)))stop()});document.documentElement.addEventListener('mouseleave',()=>stop());document.addEventListener('change',e=>{if(e.target.type==='checkbox'){const t=e.target;t.classList.remove('flip');void t.offsetWidth;t.classList.add('flip');setTimeout(()=>t.classList.remove('flip'),300);t.blur()}});const bl=()=>{const f=document.activeElement;if(f&&f!==document.body&&!/^(INPUT|TEXTAREA|SELECT)$/.test(f.tagName))f.blur()};document.documentElement.addEventListener('mouseleave',bl);document.addEventListener('mouseout',e=>{if(!e.relatedTarget)bl();else{const S=e.target.closest&&e.target.closest('.s');if(S&&!S.contains(e.relatedTarget))bl()}});addEventListener('blur',()=>stop());setInterval(()=>{if(st&&(!st.isConnected||!st.closest('.cd')||!st.closest('.cd').matches(':hover')))stop()},200)})();
</script></body></html>
'''
cog=src[src.index("const COG='")+11:src.index("';\nconst X=")]

import random as _r
def mkshat():
    R=_r.Random(11);W,H=1000,520;P=[]
    def ring(step,dmin,dmax,tones,skip):
        out=[]
        # perimeter points clockwise
        pts=[]
        x=0
        while x<W: pts.append((x,0,0,1)); x+=step*R.uniform(.7,1.3)
        y=0
        while y<H: pts.append((W,y,-1,0)); y+=step*.75*R.uniform(.7,1.3)
        x=W
        while x>0: pts.append((x,H,0,-1)); x-=step*R.uniform(.7,1.3)
        y=H
        while y>0: pts.append((0,y,1,0)); y-=step*.75*R.uniform(.7,1.3)
        n=len(pts)
        inner=[]
        for (px,py,dx,dy) in pts:
            d=R.uniform(dmin,dmax); j=R.uniform(-30,30)
            ix=px+dx*d*(1 if dx else 1)+ (j if dy else 0); iy=py+dy*d*(1 if dy else 1)+(j if dx else 0)
            inner.append((ix,iy))
        for i in range(n):
            if R.random()<skip: continue
            j=(i+1)%n
            c=R.choice(tones)
            q=[pts[i][:2],pts[j][:2],inner[j],inner[i]]
            if R.random()<.35: q=[pts[i][:2],pts[j][:2],inner[(i+(1 if R.random()<.5 else 0))%n]] if False else [pts[i][:2],pts[j][:2],inner[i] if R.random()<.5 else inner[j]]
            out.append('<polygon fill="%s" points="%s"/>'%(c,' '.join('%.0f,%.0f'%p for p in q)))
        return out
    T1=T3='color-mix(in srgb,var(--i) 58%,#000)';T2='var(--i)'
    P+=ring(110,34,78,[T1,T1,T3,T3,T2],.06)
    P+=ring(70,14,40,[T2,T3,T1],.4)
    return '<svg class="shat" viewBox="0 0 1000 520" preserveAspectRatio="none" aria-hidden="true">'+''.join(P)+'</svg>'

SHAT=mkshat()
def parts(ext): return '\n'.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob('w/*.'+ext)))
DAYJS=''.join(open(f,encoding='utf-8').read() for f in ('day/shapes.js','day/scenes.js'))
for a,b in {'CSS2':parts('css'),'NEW':parts('js').replace('/*@@DAY@@*/',DAYJS),'FUTP':open('futposes.json',encoding='utf-8').read(),'ROOM':open('room_inner.svg',encoding='utf-8').read(),'SHAT':SHAT,'DATES':dates,'QUOTES':quotes,'IC':ic,'SHARDS':shards,'DOTS':dots,'COG':cog,'PLACE':place}.items(): html=html.replace('@@'+a+'@@',b)
open('live.html','w',encoding='utf-8',newline='\n').write(html)
open('../index.html','w',encoding='utf-8',newline='\n').write(html)
import re
loc='<link rel=stylesheet href="node_modules/@fontsource/alegreya/800.css"><link rel=stylesheet href="node_modules/@fontsource/arsenal/700.css">'+''.join(f'<link rel=stylesheet href="node_modules/@fontsource/{f}/400.css">' for f in 'anton archivo-black dela-gothic-one dotgothic16 rubik-mono-one special-elite'.split())
open('live_test.html','w',encoding='utf-8').write(re.sub(r'<link href="https://fonts.googleapis[^>]*>',loc,html).replace('<link rel="preconnect" href="https://fonts.googleapis.com">','').replace('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',''))
