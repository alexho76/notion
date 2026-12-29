/* Original silhouette rig, sequence 13.
   Browser or Node; all joints use the same lengths and all hair paths use identical topology.
   Coordinate system: x right, y down, degrees clockwise. SVG viewBox 0 0 640 640. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.Silhouette13 = factory();
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";
  const W=640, H=640, RED="#ff0000", WHITE="#ffffff";
  const D=Math.PI/180, rad=a=>a*D, fmt=n=>(+n.toFixed(3)).toString();
  const v=(x,y)=>({x,y}), add=(a,b)=>v(a.x+b.x,a.y+b.y), sub=(a,b)=>v(a.x-b.x,a.y-b.y), mul=(a,t)=>v(a.x*t,a.y*t);
  const lerp=(a,b,t)=>a+(b-a)*t, rotate=(p,a)=>v(p.x*Math.cos(rad(a))-p.y*Math.sin(rad(a)),p.x*Math.sin(rad(a))+p.y*Math.cos(rad(a)));
  const local=(p,a,q)=>add(p,rotate(q,a)), down=(a,l)=>rotate(v(0,l),a), dir=a=>v(Math.cos(rad(a)),Math.sin(rad(a)));
  const norm=a=>{let l=Math.hypot(a.x,a.y)||1;return mul(a,1/l)};
  const pstr=p=>fmt(p.x)+" "+fmt(p.y);
  const path=(id,d,fill=RED,extra="")=>`<path id="${id}" d="${d}" fill="${fill}" ${extra}/>`;
  const group=(id,inner,transform="",extra="")=>`<g id="${id}" inkscape:groupmode="layer" inkscape:label="${id}" ${transform?'transform="'+transform+'"':""} ${extra}>${inner}</g>`;
  const trs=(p,a=0)=>`translate(${fmt(p.x)} ${fmt(p.y)}) rotate(${fmt(a)})`;
  const ell=(id,cx,cy,rx,ry,fill=RED,transform="")=>`<ellipse id="${id}" cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${fill}" ${transform?'transform="'+transform+'"':""}/>`;
  const BONES={thigh:118,shin:112,upperArm:87,forearm:83,shoulderL:v(-28,-115),shoulderR:v(27,-113),hipL:v(-15,0),hipR:v(17,3),neck:v(0,-133)};
  // Left/right here designate the character's persistent rig limbs; never swap them mid-sequence.
  // Angles are absolute in screen space, not inferred from shape or pixel morphs.
  const KEYFRAMES={
    A:{rootX:286,rootY:385,torso:13,head:-14,leadThigh:102,leadShin:-48,leadBoot:-52,trailThigh:75,trailShin:3,trailBoot:-10,reachUpper:97,reachFore:193,reachHand:188,freeUpper:-23,freeFore:-45,freeHand:-48,hairFlow:19,hairBend:-7,laptopOffsetX:-40,laptopOffsetY:-55,laptopDepth:60,laptopYaw:0},
    B:{rootX:262,rootY:397,torso:54,head:22,leadThigh:153,leadShin:119,leadBoot:139,trailThigh:90,trailShin:13,trailBoot:4,reachUpper:141,reachFore:190,reachHand:187,freeUpper:27,freeFore:14,freeHand:8,hairFlow:75,hairBend:8,laptopOffsetX:-29,laptopOffsetY:-55,laptopDepth:60,laptopYaw:0},
    C:{rootX:270,rootY:415,torso:75,head:5,leadThigh:155,leadShin:149,leadBoot:151,trailThigh:118,trailShin:64,trailBoot:65,reachUpper:143,reachFore:188,reachHand:191,freeUpper:11,freeFore:-53,freeHand:-31,hairFlow:119,hairBend:-19,laptopOffsetX:-24,laptopOffsetY:-55,laptopDepth:60,laptopYaw:0}
  };
  // Unwrap leg angle across the sequence explicitly: lead shin -48 -> 119 -> 149.
  // During A–B the bend opens continuously; no limb is exchanged or mirrored.
  function stateAt(t){
    t=Math.max(0,Math.min(1,t));const {A,B,C}=KEYFRAMES,k=t<=.5?t*2:(t-.5)*2;
    const h00=2*k*k*k-3*k*k+1,h10=k*k*k-2*k*k+k,h01=-2*k*k*k+3*k*k,h11=k*k*k-k*k;
    let o={};for(let key of Object.keys(A)){
      const d0=B[key]-A[key],d1=C[key]-B[key];
      // harmonic midpoint tangent maintains monotonic angle/position interpolation;
      // zero velocity at start/end and at deliberate direction changes.
      const mid=d0*d1>0?2*d0*d1/(d0+d1):0;
      o[key]=t<=.5?h00*A[key]+h01*B[key]+h11*mid:h00*B[key]+h10*mid+h01*C[key];
    }return o;
  }
  function compute(s){
    let hip=v(s.rootX,s.rootY),neck=local(hip,s.torso,BONES.neck);
    let shoulderL=local(hip,s.torso,BONES.shoulderL),shoulderR=local(hip,s.torso,BONES.shoulderR),hipL=local(hip,s.torso,BONES.hipL),hipR=local(hip,s.torso,BONES.hipR);
    let joint=(start,upper,lower,L1,L2)=>{let mid=add(start,down(upper,L1));return {start,mid,end:add(mid,down(lower,L2))}};
    let lead=joint(hipL,s.leadThigh,s.leadShin,BONES.thigh,BONES.shin),
       trail=joint(hipR,s.trailThigh,s.trailShin,BONES.thigh,BONES.shin),
       reach=joint(shoulderL,s.reachUpper,s.reachFore,BONES.upperArm,BONES.forearm),
       free=joint(shoulderR,s.freeUpper,s.freeFore,BONES.upperArm,BONES.forearm);
    let eye=local(neck,s.head,v(-25,-53)),handTip=add(reach.end,down(s.reachHand,38));
    let hinge=add(handTip,v(s.laptopOffsetX,s.laptopOffsetY));
    return {hip,neck,eye,lead,trail,reach,free,handTip,hinge};
  }
  // Design paths in local joint space. Joint shapes slightly overlap to prevent
  // holes during rotation. Every frame has the exact same path IDs and topology.
  const P={
    thigh:"M -25 -15 C -35 1 -34 25 -30 45 C -27 73 -22 94 -17 115 Q -13 129 0 129 Q 14 129 19 114 C 26 84 30 53 30 28 C 30 4 20 -13 10 -17 Q -7 -23 -25 -15 Z",
    shin:"M -17 -12 Q -26 -5 -22 15 C -21 37 -19 56 -17 79 L -14 111 Q 0 121 14 111 L 17 78 C 20 56 21 31 18 13 Q 17 -11 4 -16 Q -9 -18 -17 -12 Z",
    boot:"M -15 -18 C -21 -11 -22 0 -22 15 L -22 31 Q -25 40 -18 47 Q -10 52 10 50 L 25 48 Q 35 46 35 34 Q 33 26 23 23 L 17 18 L 17 -13 Q 2 -22 -15 -18 Z",
    upperArm:"M -16 -12 Q -26 -10 -23 10 C -22 30 -16 52 -13 77 Q -14 93 0 97 Q 15 96 17 80 C 19 60 23 34 22 13 Q 20 -8 12 -14 Q 0 -20 -16 -12 Z",
    forearm:"M -13 -10 Q -18 -4 -16 11 C -15 33 -13 57 -9 79 Q 0 87 9 79 C 13 55 16 30 16 10 Q 18 -10 5 -13 Q -5 -16 -13 -10 Z",
    // Hand begins at wrist and points along +y. Thumb on screen-left in local space.
    // Four fingers and a thumb, anatomically connected, not detached shapes.
    hand:"M -9 -5 L 8 -5 Q 13 3 15 10 L 20 22 Q 24 27 22 30 Q 19 32 15 28 L 10 22 L 13 40 Q 14 46 10 47 Q 6 47 5 42 L 2 29 L 1 47 Q 1 53 -3 53 Q -7 52 -7 46 L -8 30 L -12 44 Q -14 49 -18 47 Q -21 45 -19 40 L -16 26 L -24 32 Q -29 35 -31 31 Q -32 28 -27 24 L -16 13 Q -11 7 -9 -5 Z",
    torso:"M -28 -125 C -40 -115 -41 -96 -35 -76 C -30 -54 -23 -37 -26 -23 C -30 -7 -32 11 -24 23 Q -13 35 1 32 Q 17 34 30 22 Q 35 12 30 -8 Q 25 -30 28 -46 C 32 -68 38 -89 39 -104 Q 39 -123 20 -128 L 10 -134 Q 0 -138 -10 -134 Z",
    neck:"M -15 9 C -11 -3 -12 -16 -14 -26 L 14 -26 C 12 -16 11 -4 18 9 Q 0 22 -15 9 Z",
    head:"M -29 -15 Q -37 -22 -37 -33 L -45 -38 Q -49 -40 -44 -46 L -43 -63 C -37 -81 -20 -92 -1 -94 C 22 -97 44 -85 51 -67 C 58 -53 56 -39 50 -30 L 54 -24 Q 51 -17 43 -15 Q 39 -5 27 0 Q 10 8 -5 2 Q -23 -1 -29 -15 Z",
    // Hairline/headphone accents are red shape components, not decorative highlights.
    fringe:"M -41 -55 Q -44 -77 -25 -88 Q -4 -103 20 -92 Q 45 -84 51 -65 Q 35 -76 17 -80 Q 0 -79 -8 -64 L -14 -73 L -24 -61 L -27 -71 L -36 -58 Z",
    ear:"M 34 -59 Q 50 -64 56 -52 L 57 -35 Q 55 -23 43 -24 Q 32 -26 31 -38 L 31 -48 Q 30 -55 34 -59 Z"
  };
  // One fixed root per lock, each path is M C C C C Z at all frames; no strand births or deaths.
  const LOCKS=[
   {id:"hair-01-crown",root:v(25,-77),len:123,off:-39,w:10,bend:-25,curl:72},
   {id:"hair-02-upper",root:v(37,-69),len:178,off:-25,w:15,bend:-38,curl:68},
   {id:"hair-03-main",root:v(44,-56),len:245,off:-9,w:17,bend:-40,curl:79},
   {id:"hair-04-middle",root:v(43,-44),len:249,off:8,w:18,bend:-29,curl:85},
   {id:"hair-05-lower",root:v(42,-32),len:223,off:24,w:13,bend:-22,curl:108},
   {id:"hair-06-under",root:v(29,-23),len:195,off:40,w:10,bend:-16,curl:97},
   {id:"hair-07-front-lock",root:v(-15,-27),len:114,off:63,w:8,bend:19,curl:-55}
  ];
  function lockGeometry(s,j,L){
    // All locks have the same start identity and four cubic outline segments at
    // every time. Their ends lag and curl; no rigid triangles or strand swaps.
    const a=local(j.neck,s.head,L.root),heading=s.hairFlow+L.off,d=dir(heading),n=dir(heading+90);
    const initial=dir(s.hairFlow*.55+s.head*.45+28+L.off*.25);
    const bend=L.bend+s.hairBend;
    const m=add(add(a,mul(d,L.len*.53)),mul(n,bend));
    const tip=add(add(a,mul(d,L.len*.92)),mul(n,L.len*.13));
    const c1=add(a,mul(initial,L.len*.27)),c2=sub(m,mul(d,L.len*.19)),
          c3=add(m,mul(d,L.len*.28)),c4=sub(tip,mul(dir(heading+L.curl),L.len*.16));
    const normal=(x,y)=>{const p=norm(sub(y,x));return v(-p.y,p.x)};
    const nu=normal(a,c1),nm=n,nt=normal(c4,tip);
    const l= L.w;
    const offset=(p,n,k)=>add(p,mul(n,k));
    const rootL=offset(a,nu,l*.45),rootR=offset(a,nu,-l*.45);
    const mL=offset(m,nm,l*.65),mR=offset(m,nm,-l*.65);
    return {root:a,tip,c1,c2,d:`M ${pstr(rootL)} C ${pstr(offset(c1,nu,l*.88))} ${pstr(offset(c2,nm,l*.84))} ${pstr(mL)} C ${pstr(offset(c3,nm,l*.57))} ${pstr(offset(c4,nt,l*.16))} ${pstr(tip)} C ${pstr(offset(c4,nt,-l*.16))} ${pstr(offset(c3,nm,-l*.57))} ${pstr(mR)} C ${pstr(offset(c2,nm,-l*.84))} ${pstr(offset(c1,nu,-l*.88))} ${pstr(rootR)} Z`};
  }
  // Laptop is a real 3D clamshell in an orthographic projection. The screen normal
  // vector is solved from screen centre to the eye target, then the keyboard is
  // folded 100 degrees from screen-up around the single hinge.
  const v3=(x,y,z)=>({x,y,z}),a3=(a,b)=>v3(a.x+b.x,a.y+b.y,a.z+b.z),m3=(a,t)=>v3(a.x*t,a.y*t,a.z*t),s3=(a,b)=>a3(a,m3(b,-1));
  const d3=(a,b)=>a.x*b.x+a.y*b.y+a.z*b.z, n3=a=>m3(a,1/(Math.hypot(a.x,a.y,a.z)||1)),cross=(a,b)=>v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);
  function laptopGeometry(s,j){
    const hinge=v3(j.hinge.x,j.hinge.y,0),eyes=v3(j.eye.x,j.eye.y,s.laptopDepth),up=v3(0,-1,0);
    const hw=48,sh=68,depth=56,hingeAngle=100;
    const ergonomicNormal=target=>n3(v3(target.x,target.y*.18,target.z));
    let normal=ergonomicNormal(s3(eyes,hinge)),U,R,center;
    for(let k=0;k<10;k++){U=n3(s3(up,m3(normal,d3(up,normal))));center=a3(hinge,m3(U,sh/2));normal=ergonomicNormal(s3(eyes,center));}
    U=n3(s3(up,m3(normal,d3(up,normal))));R=n3(cross(normal,U));center=a3(hinge,m3(U,sh/2));
    const base=n3(a3(m3(U,Math.cos(rad(hingeAngle))),m3(normal,Math.sin(rad(hingeAngle)))));
    let a=a3(hinge,m3(R,-hw)),b=a3(hinge,m3(R,hw)),c=a3(b,m3(U,sh)),d=a3(a,m3(U,sh)),e=a3(a,m3(base,depth)),f=a3(b,m3(base,depth));
    const poly=pts=>"M "+pts.map(p=>fmt(p.x)+" "+fmt(p.y)).join(" L ")+" Z";
    let deck=poly([a,b,f,e]),screen=poly([a,b,c,d]);
    return {normal,U,R,base,center,hinge,screen,deck,screenCorners:[a,b,c,d],deckCorners:[a,b,f,e],aimDot:d3(normal,n3(s3(eyes,center))),hingeAngle};
  }
  function rigBody(s,j){
    // Limb paths are individually selectable. The two lower legs are always the
    // same functions/IDs and rotations are absolute; no bitmap tracing.
    const limbleg=(label,L,a,b,c)=>group(label,
      group(label+"-thigh",path(label+"-thigh-shape",P.thigh),trs(L.start,a))+
      group(label+"-shin",path(label+"-shin-shape",P.shin),trs(L.mid,b))+
      group(label+"-boot",path(label+"-boot-shape",P.boot),trs(L.end,c)));
    const limbarm=(label,L,a,b,c,flip=false)=>group(label,
      group(label+"-upper-arm",path(label+"-upper-arm-shape",P.upperArm),trs(L.start,a))+
      group(label+"-forearm",path(label+"-forearm-shape",P.forearm),trs(L.mid,b))+
      group(label+"-hand",path(label+"-hand-shape",P.hand),trs(L.end,c)+(flip?" scale(-1 1)":"")));
    const hair=LOCKS.map(l=>group(l.id,path(l.id+"-shape",lockGeometry(s,j,l).d))).join("");
    return group("hair",hair)+
      limbleg("trail-leg",j.trail,s.trailThigh,s.trailShin,s.trailBoot)+
      limbarm("reach-arm",j.reach,s.reachUpper,s.reachFore,s.reachHand,true)+
      group("torso",path("torso-shape",P.torso),trs(j.hip,s.torso))+
      limbleg("lead-leg",j.lead,s.leadThigh,s.leadShin,s.leadBoot)+
      limbarm("free-arm",j.free,s.freeUpper,s.freeFore,s.freeHand,false)+
      group("head",path("neck-shape",P.neck)+path("head-shape",P.head)+path("fringe-shape",P.fringe)+path("ear-shape",P.ear)+
        group("glasses",ell("glasses-near",-13,-53,14,16,WHITE,"rotate(8 -13 -53)")+
        ell("glasses-far",-38,-54,9,13,WHITE,"rotate(-8 -38 -54)")),trs(j.neck,s.head));
  }
  function skeleton(j,s){
    const lines=[["lead-thigh",j.lead.start,j.lead.mid],["lead-shin",j.lead.mid,j.lead.end],["trail-thigh",j.trail.start,j.trail.mid],["trail-shin",j.trail.mid,j.trail.end],["reach-upper",j.reach.start,j.reach.mid],["reach-fore",j.reach.mid,j.reach.end],["free-upper",j.free.start,j.free.mid],["free-fore",j.free.mid,j.free.end],["body",j.hip,j.neck],["screen-aim",j.eye,j.hinge]];
    return '<g id="joint-guides" fill="none" stroke="#71d8ed" stroke-width="2.5" stroke-dasharray="5 5">'+lines.map(([n,a,b])=>`<line id="guide-${n}" x1="${fmt(a.x)}" y1="${fmt(a.y)}" x2="${fmt(b.x)}" y2="${fmt(b.y)}"/>`).join("")+
     '</g><g fill="#71d8ed">'+[j.hip,j.neck,j.lead.start,j.lead.mid,j.lead.end,j.trail.start,j.trail.mid,j.trail.end,j.reach.start,j.reach.mid,j.reach.end,j.free.start,j.free.mid,j.free.end,...LOCKS.map(l=>lockGeometry(s,j,l).root)].map((p,i)=>`<circle id="joint-${i}" cx="${fmt(p.x)}" cy="${fmt(p.y)}" r="4"/>`).join("")+'</g>';
  }
  function svg(t,{guides=false,state=null}={}){
    const s=state||stateAt(t),j=compute(s),lap=laptopGeometry(s,j);
    const laptop=group("laptop",group("laptop-screen",path("screen-plane",lap.screen))+group("laptop-keyboard",path("keyboard-plane",lap.deck))+group("laptop-hinge",`<line id="hinge-axis" x1="${fmt(lap.screenCorners[0].x)}" y1="${fmt(lap.screenCorners[0].y)}" x2="${fmt(lap.screenCorners[1].x)}" y2="${fmt(lap.screenCorners[1].y)}" stroke="${RED}" stroke-width="2" stroke-linecap="round"/>`), "",`data-hinge-angle="${lap.hingeAngle}" data-aim-dot="${fmt(lap.aimDot)}"`);
    // Laptop drawn on top. No white other than the lenses.
    return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="Floating red silhouette with glasses and laptop"><title>13 — Floating silhouette</title><desc>Articulated vector keyframe; red body, white lenses, transparent background.</desc><g id="rig-root" transform="translate(32 32) scale(0.9)">${rigBody(s,j)}${laptop}${guides?skeleton(j,s):""}</g></svg>`;
  }
  function updateElement(element,t,{guides=false}={}){
    // The DOM remains mounted. Update only the geometry attributes, preserving
    // IDs, groups and CSS bindings; intended for existing web/Notion embeds.
    if(!element || typeof DOMParser==="undefined")throw Error("updateElement requires a browser SVG element");
    const next=new DOMParser().parseFromString(svg(t,{guides}),"image/svg+xml").documentElement;
    const old=new Map(Array.from(element.querySelectorAll("[id]"),n=>[n.id,n]));
    for(const n of next.querySelectorAll("[id]")){
      const target=old.get(n.id);if(!target)continue;
      for(const k of ["transform","d","cx","cy","rx","ry","x1","y1","x2","y2","data-aim-dot"])
        if(n.hasAttribute(k))target.setAttribute(k,n.getAttribute(k));
    }return element;
  }
  return {W,H,BONES,KEYFRAMES,LOCKS,compute,laptopGeometry,lockGeometry,stateAt,svg,updateElement};
});
