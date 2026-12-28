{
const SEAM={A:[354,1],B1:[363,1],B2:[351,1],B3:[375,1],C:[331,1]},POSTER={kehlani:[95,-1],ariana:[88,-1],steve:[88,-1],weeknd:[97,-1]};
const seam=s=>{const st=n(s).style,k=FACE[st]?st:s.st,[x,side]=printed(s)?POSTER[s.o.e]||[372,1]:SEAM[k],r=rnd(s.k+53),pts=[];for(let y=0;y<=176;y+=4)pts.push([x+(r()-.5)*2.6,y,.8+r()*2]);return{x,side,pts}};
const poly=a=>`polygon(${a.map(([x,y])=>`${x.toFixed(1)}px ${y.toFixed(1)}px`).join()})`;
const half=({side,pts},which)=>{const far=side*which>0?540:-80,l=pts.map(([x,y])=>[x,y]);return[[far,-60],[l[0][0],-60],...l,[l.at(-1)[0],236],[far,236]]};
const fibre=({side,pts},which,a,b)=>{const l=pts.filter(p=>p[1]>=a&&p[1]<=b),o=-side*which;return l.length<2?[]:[...l.map(([x,y])=>[x-o*.7,y]),...l.map(([x,y,w])=>[x+o*w,y]).reverse()]};
const REST={x:11,y:7,a:4.5};
let ac,vol,src,quiet=false,last=0;try{quiet=localStorage.getItem('ticket-sound')==='off'}catch{}
const wake=()=>{if(quiet)return;try{if(!ac){ac=new AudioContext;const sr=ac.sampleRate,b=ac.createBuffer(1,sr*3,sr),d=b.getChannelData(0);
  for(let i=0,snap=0,env=0;i<d.length;i++){if(Math.random()<230/sr)snap=Math.max(snap,.2+Math.random()**3*1.3);snap*=1-620/sr;env+=(snap-env)*Math.min(1,9000/sr);d[i]=(Math.random()*2-1)*(.09+env)}
  const node=(type,f,q,g=0)=>{const n=ac.createBiquadFilter();n.type=type;n.frequency.value=f;n.Q.value=q;n.gain.value=g;return n};
  src=ac.createBufferSource();src.buffer=b;src.loop=true;vol=ac.createGain();vol.gain.value=0;
  src.connect(node('highpass',1300,.5)).connect(node('peaking',4800,.7,5)).connect(node('lowpass',11000,.5)).connect(vol).connect(ac.destination);src.start()}ac.resume()}catch{ac=null}};
const hiss=(level,hold=.03,fade=.014)=>{if(quiet||!ac)return;const t=ac.currentTime,g=vol.gain;g.cancelScheduledValues(t);g.setTargetAtTime(level,t,.004);g.setTargetAtTime(0,t+hold,fade)};
const ripping=by=>{const now=performance.now(),speed=Math.min(3,by/Math.max(8,now-last)*1000);last=now;if(ac&&!quiet)src.playbackRate.setTargetAtTime(.88+speed*.09,ac.currentTime,.03);hiss(.13+speed*.05)};
const css=document.createElement('style');css.textContent=`
.rip,.rip .half,.rip .cutout{position:absolute;inset:0}
.rip .sh{display:none}.rip .half{filter:drop-shadow(0 2px 2px rgba(0,0,0,.4)) drop-shadow(0 9px 10px rgba(0,0,0,.38))}
.rip .stubby{visibility:hidden}.rip.cut .stubby{visibility:visible}
.rip .fib{position:absolute;inset:0;background:#fbf7ec;display:none}.rip.cut .fib{display:block}
.rip.ease .half{transition:transform .3s cubic-bezier(.2,1.3,.4,1)}
.rip .grip{position:absolute;top:-6px;bottom:-6px;cursor:grab;touch-action:none;-webkit-user-select:none;user-select:none}.rip .grip:active{cursor:grabbing}
.ripbar{display:flex;flex-wrap:wrap;justify-content:center;gap:0 20px;font-size:14px}
.ripbar button{min-height:44px;font-weight:500;color:#fff;text-underline-offset:.22em;text-decoration-thickness:1px}.ripbar button:hover{text-decoration-line:underline}
.ripbar button+button{color:rgba(255,255,255,.76)}`;document.head.append(css);
window.ripper=()=>{
 let p=0,dir=1,sides=[],bars=[],raf=0,drag=false;
 const paint=()=>{for(const{box,g,back}of sides){const d=back?-dir:dir,[body,stub]=box.querySelectorAll('.half'),cx=g.side>0?(g.x+460)/2:g.x/2;box.classList.toggle('cut',p>0);
  const grip=box.querySelector('.grip');if(grip)grip.hidden=p>=1;
  body.firstElementChild.style.clipPath=p?poly(half(g,-1)):'';let tx=0,ty=0,a=0,bx=0;
  if(p>=1){tx=g.side*REST.x;ty=back?-REST.y:REST.y;a=(back?-1:1)*g.side*REST.a;bx=-g.side*4}
  else if(p>0){a=g.side*d*p*p*10;const t=a*Math.PI/180,py=d>0?p*176:(1-p)*176,ux=cx-g.x,uy=88-py;tx=ux*Math.cos(t)-uy*Math.sin(t)-ux;ty=ux*Math.sin(t)+uy*Math.cos(t)-uy}
  stub.style.transformOrigin=`${cx}px 88px`;stub.style.transform=p?`translate(${tx}px,${ty}px) rotate(${a}deg)`:'';body.style.transform=bx?`translateX(${bx}px)`:'';
  const from=d>0?0:(1-p)*176,to=d>0?p*176:176;[[body,-1],[stub,1]].forEach(([h,w])=>{h.lastElementChild.style.clipPath=poly(fibre(g,w,from,to).concat([[-9,-9]]).length>1?fibre(g,w,from,to):[[0,0],[0,0],[0,0]])})}
  bars.forEach(label)};
 const label=b=>{b.firstChild.textContent=p>=1?'Put it back':'Tear the stub';b.lastChild.textContent=quiet?'Sound off':'Sound on';b.lastChild.setAttribute('aria-pressed',!quiet)};
 const ease=on=>sides.forEach(x=>x.box.classList.toggle('ease',on));
 const to=v=>{v=Math.min(1,v);if(v<=p)return;ripping(v-p);
  p=v>=.97?1:v;if(p>=1){ease(true);hiss(.3,.025,.022);
   navigator.vibrate?.(12);drag=false;api.done?.()}paint()};
 const snap=()=>{cancelAnimationFrame(raf);if(matchMedia('(prefers-reduced-motion:reduce)').matches)return to(1);let t0,a=p,ms=280*Math.sqrt(1-p);const f=t=>{t0??=t;const q=Math.min(1,(t-t0)/ms);to(a+(1-a)*q*q);if(p<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)};
 const api={
  get torn(){return p>=1},lock:false,done:null,seam,half,fibre,REST,
  mount(el,s,back=false){pen(el);const face=el.innerHTML,g=seam(s);sides=sides.filter(x=>x.back!==back&&x.box.isConnected);
   el.innerHTML=`<div class="rip"><div class="half"><div class="cutout">${face}</div><div class="fib"></div></div><div class="half stubby"><div class="cutout" aria-hidden="true">${face}</div><div class="fib"></div></div>${api.lock?'':`<div class="grip" style="${g.side>0?`left:${g.x-20}px;right:-6px`:`left:-6px;width:${g.x+26}px`}"></div>`}</div>`;
   const box=el.firstChild;box.querySelector('.stubby .cutout').style.clipPath=poly(half(g,1));sides.push({box,g,back});if(!api.lock)hold(box.querySelector('.grip'),box,g,back);paint()},
  tear(){if(p<1){wake();snap()}},
  reset(soft){cancelAnimationFrame(raf);if(!p)return;if(!soft){p=0;dir=1;ease(false);return paint()}
   ease(true);sides.forEach(({box})=>box.querySelectorAll('.half').forEach(h=>h.style.transform='none'));p=.001;setTimeout(()=>{if(p===.001){p=0;dir=1;ease(false);paint()}},310)},
  bar(el){el.classList.add('ripbar');el.innerHTML='<button type="button"></button><button type="button"></button>';el.firstChild.onclick=()=>{p>=1?api.reset(true):api.tear();label(el);if(p<.01)el.firstChild.textContent='Tear the stub'};
   el.lastChild.onclick=()=>{quiet=!quiet;try{localStorage.setItem('ticket-sound',quiet?'off':'on')}catch{}wake();if(quiet)vol?.gain.setTargetAtTime(0,ac.currentTime,.02);else hiss(.2,.1,.02);bars.forEach(label)};bars.push(el);label(el)}};
 function hold(grip,box,g,back){let x0,y0,p0,moved;
  const at=e=>{const r=box.getBoundingClientRect(),k=grip._k;return[(e.clientX-grip._l)/k,(e.clientY-grip._t)/k]};
  grip.onpointerdown=e=>{if(e.button||p>=1)return;cancelAnimationFrame(raf);wake();const r=box.getBoundingClientRect();grip._k=r.width/460;grip._l=r.left;grip._t=r.top;[x0,y0]=at(e);p0=p;moved=false;drag=true;ease(false);grip.setPointerCapture(e.pointerId)};
  grip.onpointermove=e=>{if(!drag||!grip.hasPointerCapture(e.pointerId))return;const[x,y]=at(e),dy=y-y0,out=(x-x0)*g.side;if(!moved&&Math.hypot(dy,x-x0)<5)return;
   if(!moved){moved=true;if(!p)dir=(dy<0&&-dy>out?-1:1)*(back?-1:1)}
   const d=back?-dir:dir;to(p0+Math.max(dy*d,out*1.3)/112);
   if(p>.65&&p<1){drag=false;snap()}};
  grip.onpointerup=grip.onpointercancel=()=>{drag=false};
  grip.addEventListener('click',e=>{if(moved){moved=false;e.stopPropagation();e.preventDefault()}})}
 return api}}
