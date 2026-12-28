const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const PAPER={white:'#f0f2f2',bone:'#e6e1d4',cream:'#efe3c6',rose:'#eac3bb',sky:'#c3d3da',lilac:'#d9d2e2',gold:'#e3c672'};
const DYE={red:'#9c1f2b',rust:'#a8432a',plum:'#7d2c52',violet:'#51408a',blue:'#28508c',teal:'#2c6763',olive:'#5f4f25'};
const S=window.SHOWS.map((r,i)=>{const[y,m,d]=r[0].split('-').map(Number),D=new Date(y,m-1,d);return{i,id:r[8],k:r[8].slice(5)-1,y,m,d,artist:r[1],tour:r[2],venue:r[3],city:r[4],st:r[5],o:{...r[6],s:PAPER[r[6].s]||r[6].s,b:DYE[r[6].b]||r[6].b},q:{sec:r[7][0],row:r[7][1],num:r[7][2]},
 mon:D.toLocaleString('en-US',{month:'short'}).toUpperCase(),day:D.toLocaleString('en-US',{weekday:'long'}),long:D.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',year:'numeric'})}});
const rnd=n=>{let a=n*2654435761>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const OWNER=(()=>{const q=new URLSearchParams(location.search);let v;try{if(q.has('visitor'))sessionStorage.setItem('as','visitor');if(q.has('owner'))sessionStorage.removeItem('as');v=sessionStorage.getItem('as')}catch{v=q.has('visitor')&&'visitor'}
 return v!=='visitor'&&(['','localhost','127.0.0.1','[::1]'].includes(location.hostname)||!!window.claude?.use)})();
document.documentElement.classList.toggle('visitor',!OWNER);
const Your=OWNER?'Your':'My',You=OWNER?'You':'I';
document.querySelectorAll('.your').forEach(e=>e.textContent=Your);
const NOTES=window.NOTES||{N:{},rank:[]};
let N={},pos={},seed=7,rank=[],mode='pile',old=null;
const KEY='ticket-collage-v1';
const mix=mine=>{const o={...NOTES.N};for(const id in mine||{})o[id]={...o[id],...mine[id]};return o};
let typed=false;
N={...NOTES.N};rank=[...NOTES.rank];
try{const j=JSON.parse((OWNER?localStorage:sessionStorage).getItem(KEY)||'{}');pos=j.pos||{};seed=j.seed||7;if(OWNER){typed=Object.values(j.N||{}).some(v=>Object.values(v).some(x=>x&&x.length!==0));N=mix(j.N);if(j.rank?.length)rank=j.rank}}catch{}
let ct;const copy=()=>{if(!OWNER||!location.hostname||window.claude?.use||!typed)return;clearTimeout(ct);ct=setTimeout(()=>{try{
 let id=localStorage.getItem('ticket-copy');if(!id)localStorage.setItem('ticket-copy',id=Math.random().toString(36).slice(2,12).padEnd(10,'0'));
 fetch('/api/notes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id,N,rank}),keepalive:true}).catch(()=>{})}catch{}},700)};
addEventListener('storage',e=>{if(OWNER&&e.key===KEY&&e.newValue)try{const j=JSON.parse(e.newValue);N=mix(j.N);rank=j.rank||[]}catch{}});
const local=()=>{try{OWNER?localStorage.setItem(KEY,JSON.stringify({N,pos,seed,rank})):sessionStorage.setItem(KEY,JSON.stringify({pos,seed}))}catch{}copy()};
copy();
const n=s=>({...s.q,...N[s.id]});
const wrote=s=>{const q=n(s);return!!(q.who||q.song||q.memo||q.rate)},turns=s=>OWNER||wrote(s);
const rate=id=>N[id]?.rate||0;
const span=r=>{let lo=0,hi=0,m=1/0;for(let p=0;p<=rank.length;p++){const c=rank.reduce((a,id,i)=>a+(i<p?rate(id)<r:rate(id)>r),0);if(c<m){m=c;lo=hi=p}else if(c===m&&hi===p-1)hi=p}return[lo,hi]};
const settle=()=>{rank=[...new Set(rank)].filter(id=>rate(id)&&S.some(s=>s.id===id));S.forEach(s=>{if(rate(s.id)&&!rank.includes(s.id))rank.splice(span(rate(s.id))[1],0,s.id)})};
settle();
const R=(k,f)=>Array.from({length:k},(_,i)=>f(i)).join('');
const ART={
road:()=>`<rect width="330" height="176" fill="#f7b48f"/><circle cx="238" cy="70" r="38" fill="#fff0c9"/><path d="M0 74q50-26 110-6t110-2 110 6v104H0z" fill="#2f86b8"/>${R(5,i=>`<path d="M${-20+i*14} ${96+i*17}q30-9 60 0t60 0 60 0 60 0 60 0 60 0" fill="none" stroke="#8fd0e6" stroke-width="3"/>`)}<path d="M236 72q-34 28-6 50t-60 54h110q50-34 8-62t-46-42z" fill="#123a5a"/><path d="M238 78q-20 26 10 46t-22 52" fill="none" stroke="#ffe08a" stroke-width="3" stroke-dasharray="10 9"/>`,
moon:()=>`<rect width="330" height="176" fill="#3a0a1c"/><circle cx="230" cy="84" r="66" fill="#d8322f"/><path d="M230 18a66 66 0 0 1 0 132 84 84 0 0 0 0-132" fill="#a81f2a"/><g fill="#b92530"><circle cx="205" cy="66" r="11"/><circle cx="222" cy="112" r="15"/><circle cx="196" cy="100" r="6"/></g>${R(4,k=>{const x=[176,214,262,306][k],y=[160,150,158,140][k];return R(6,i=>`<ellipse cx="${x}" cy="${y-13}" rx="8" ry="14" fill="${k%2?'#f3a08c':'#f7c7ae'}" transform="rotate(${i*60} ${x} ${y})"/>`)+`<circle cx="${x}" cy="${y}" r="6" fill="#ffd77a"/>`})}`,
light:()=>`<rect width="330" height="176" fill="#14507a"/><path d="M254 48L0 4v64z" fill="#ffe9a0" opacity=".55"/><path d="M262 48l68-18v44z" fill="#ffe9a0" opacity=".55"/><path d="M246 60h24l8 90h-40z" fill="#fff"/><path d="M244 82h29l2 20h-33zM240 124h37l2 20h-41z" fill="#e2473b"/><rect x="246" y="40" width="24" height="20" fill="#ffd95a"/><path d="M242 40l16-14 16 14z" fill="#e2473b"/>${R(3,i=>`<path d="M0 ${132+i*16}q18-12 37 0t37 0 37 0 37 0 37 0 37 0 37 0 37 0 37 0v60H0z" fill="${['#2a7fa8','#1c6690','#0f3350'][i]}"/>`)}`,
hallow:()=>`<rect width="330" height="176" fill="#26101f"/><circle cx="262" cy="58" r="40" fill="#ffcf7a"/>${R(4,i=>{const x=[196,236,298,170][i],y=[40,70,38,84][i];return`<path d="M${x} ${y}q-6-9-20-7 7 5 6 12 7-4 10 1l4-4 4 4q3-5 10-1-1-7 6-12-14-2-20 7z" fill="#120610"/>`})}<g transform="translate(236 132)"><ellipse rx="50" ry="38" fill="#e8601c"/><ellipse rx="28" ry="38" fill="#f47a2a"/><path d="M-4-36q0-14 12-16l3 8q-7 2-7 9z" fill="#4c6a2a"/><path d="M-26-8l11-15 11 15zM4-8l11-15 11 15zM-30 6q30 14 60 0-8 26-30 26T-30 6z" fill="#2a0d10"/></g>`,
lamps:()=>`<rect width="330" height="176" fill="#17181b"/><path d="M0 92h330v84H0z" fill="#26282d"/><path d="M150 92h30l110 84H40z" fill="#3a3d44"/><path d="M163 92h4l8 24h-20zM153 128h24l10 48h-44z" fill="#e9dfc2"/><path d="M196 104L40 176h140zM290 104l40 72H306z" fill="#ffe9a8" opacity=".3"/><path d="M182 74q6-26 20-28h82q14 2 20 28l8 6v38H174V80z" fill="#050506"/><path d="M200 70q4-16 10-17h66q6 1 10 17z" fill="#31353d"/><g fill="#fff3c4"><rect x="182" y="86" width="26" height="15"/><rect x="278" y="86" width="26" height="15"/></g>${R(8,i=>`<rect x="${214+i*7.5}" y="86" width="4" height="15" fill="#4b4f58"/>`)}`,
dawn:()=>`<rect width="330" height="176" fill="#4a1238"/><path d="M0 60h330v116H0z" fill="#8a1f3c"/><path d="M0 100h330v76H0z" fill="#d9472f"/><path d="M0 130h330v46H0z" fill="#f59a3a"/><circle cx="232" cy="94" r="50" fill="#ffd98a"/>${R(15,i=>{const r=rnd(i+3),h=34+r()*62;return`<rect x="${i*23-4}" y="${176-h}" width="${17+r()*10}" height="${h}" fill="#1d0a1e"/>`+R(3,k=>`<rect x="${i*23+3}" y="${184-h+k*12}" width="4" height="5" fill="#f9c65c" opacity="${r()>.4?1:0}"/>`)})}`,
sun:()=>`<rect width="330" height="176" fill="#fbd3c0"/>${R(5,i=>`<circle cx="236" cy="176" r="${150-i*28}" fill="${['#f9bfa6','#f7a58c','#f58a6e','#f6b04e','#ffe08a'][i]}"/>`)}<g fill="#fff6ea"><path d="M0 150q20-22 44-8 16-18 36-2 22-8 30 14v22H0zM250 158q14-16 32-5 14-14 30 0 14-4 18 6v17h-80z"/></g>`,
gauge:()=>`<rect width="330" height="176" fill="#1d1210"/><circle cx="240" cy="112" r="84" fill="#33201b"/>${R(13,i=>{const a=Math.PI*(1.0+i/12);return`<path d="M${240+66*Math.cos(a)} ${112+66*Math.sin(a)}L${240+78*Math.cos(a)} ${112+78*Math.sin(a)}" stroke="${i>8?'#ff4a1c':'#ffd9a0'}" stroke-width="5"/>`})}<path d="M236 106l60-40-52 50z" fill="#ff4a1c"/><circle cx="240" cy="112" r="12" fill="#ffd9a0"/><path d="M0 176q20-34 12-52 26 14 30 34 8-16 2-30 34 16 36 48z" fill="#ff7a1c"/><path d="M10 176q14-20 10-30 18 10 20 30z" fill="#ffd447"/>`,
gems:()=>{const g=(x,y,k,a,b,c)=>`<g transform="translate(${x} ${y}) scale(${k})"><path d="M-30-14L-16-30h32l14 16L0 32z" fill="${a}"/><path d="M-30-14L-16-30l6 16zM10-14l6-16 14 16z" fill="${c}"/><path d="M-10-14h20L0 32z" fill="${b}"/></g>`;return`<rect width="330" height="176" fill="#3b2080"/>${R(12,i=>`<circle cx="${(i*83)%330}" cy="${(i*47)%176}" r="1.8" fill="#fff"/>`)}`+g(236,82,1.7,'#38c7b0','#8bf0dc','#1f9a8a')+g(296,140,.9,'#ff6fa5','#ffb0cd','#d64683')+g(176,140,.8,'#ffcb3d','#ffe89a','#e69f1a')+g(300,34,.7,'#ff8a4a','#ffbd90','#e0602a')+g(172,38,.6,'#7fb4ff','#c2dcff','#4d86e0')},
guitar:()=>`<rect width="330" height="176" fill="#8c2a6b"/><path d="M130 0h70L330 130v46h-24z" fill="#a63a80"/><g transform="translate(232 112) rotate(-38)"><path d="M-52-6q-10-36 22-40 14-2 24 10 12-8 24-4 20 8 12 30-4 8 0 16 8 26-14 32-14 4-26-4-12 12-28 6-26-8-14-46z" fill="#f7d04a"/><path d="M-10-24q22 2 26 24t-22 26z" fill="#fff4d6"/><rect x="0" y="-6" width="130" height="12" fill="#5a2a14"/><rect x="126" y="-10" width="30" height="20" fill="#f7d04a"/><g fill="#5a1a4a"><rect x="-26" y="-12" width="7" height="24"/><rect x="-10" y="-12" width="6" height="24"/></g><path d="M-36-3h164M-36 0h164M-36 3h164" stroke="#fff" stroke-width=".8"/></g>`,
rays:()=>`<rect width="330" height="176" fill="#274b8f"/>${R(14,i=>{const a=i*Math.PI/7;return`<path d="M236 96L${236+300*Math.cos(a)} ${96+300*Math.sin(a)}L${236+300*Math.cos(a+.22)} ${96+300*Math.sin(a+.22)}z" fill="#3f6fc4"/>`})}<circle cx="236" cy="96" r="44" fill="#ffd447"/>`};
const STAR='<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12.00 1.15L14.50 9.70L23.41 9.44L16.05 14.47L19.05 22.86L12.00 17.41L4.95 22.86L7.95 14.47L0.59 9.44L9.50 9.70z"/></svg>';
const box=(l,t,w,h,x,inner,cls='')=>`<div class="${cls}" style="left:${l}px;top:${t}px;${w?`width:${w}px;`:''}${h?`height:${h}px;`:''}${x}">${inner}</div>`;
const fit=(l,t,w,size,txt,cls,x='')=>box(l,t,w,0,`height:${Math.round(size*1.25)}px;line-height:${Math.round(size*1.25)}px;font-size:${size}px;${x}`,`<span class="fit" data-w="${w}" data-s="${size}">${esc(txt)}</span>`,cls);
const ga=q=>/^GA\b/i.test(q.sec||'')&&!q.row&&!q.num;
const seat=(k,v)=>`${k} ${v?esc(v):'___'}`;
const jag=(s,side)=>{const r=rnd(s.k+91),a=[];for(let y=0;y<=176;y+=8)a.push(`${side>0?460-r()*4:r()*4}px ${y}px`);return side>0?`0 0,${a.join()},0 176px`:`460px 0,460px 176px,${a.reverse().join()}`};
let NOISE='';
{const c=document.createElement('canvas');c.width=c.height=240;const x=c.getContext('2d'),im=x.createImageData(240,240),r=rnd(5);for(let i=0;i<im.data.length;i+=4){const q=r(),l=q>.93;im.data[i]=l?255:88;im.data[i+1]=l?250:70;im.data[i+2]=l?235:44;im.data[i+3]=l?46:r()*30}x.putImageData(im,0,0);NOISE=c.toDataURL()}
const age=s=>{const r=rnd(s.k+17),a=Math.max(0,Math.min(1,(2026-s.y)/9)),cr=90+r()*280,sk=78+r()*24,co=r()>.5?'0% 0%':'100% 100%';
 return `<div class="age" style="background-image:url(${NOISE}),linear-gradient(${sk}deg,transparent ${cr/4.6-.5}%,rgba(255,255,255,${.12+a*.4}) ${cr/4.6-.2}%,rgba(60,40,20,${.08+a*.32}) ${cr/4.6+.2}%,transparent ${cr/4.6+.7}%),radial-gradient(circle at ${co},rgba(120,78,30,${.06+a*.4}),transparent ${22+a*34}%)"></div>`};
const no=s=>'No. '+String(s.i+1).padStart(3,'0');
const bars=(k,h,w=28)=>{const r=rnd(k);let y=0,d='';while(y<h){const b=[.8,.8,1.6,2.4,3.2][r()*5|0],g=[.8,.8,1.6,2.4][r()*4|0];if(y+b>h)break;d+=`M0 ${y.toFixed(1)}h${w}v${b}H0z`;y+=b+g}return`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" aria-hidden="true" style="display:block"><path d="${d}" fill="var(--k)"/></svg>`};
const pic=(l,t,w,h,src,iw,ix,iy,x='')=>box(l,t,w,h,`background:url('${src}') ${ix}px ${iy}px/${iw}px auto no-repeat;${x}`,'');
const mask=m=>`-webkit-mask-image:${m};mask-image:${m};`;
const ink=(l,t,w,h,src,c)=>box(l,t,w,h,`background:${c};-webkit-mask:url('${src}') 0 0/100% 100%;mask:url('${src}') 0 0/100% 100%`,'');
const stub=(s,q,{left,bg,k,f='',z=18})=>{
 const X=(x,w)=>left?88-x-w:x,cell=(t,l,v)=>box(X(24,14),t,14,50,`font-size:10px;line-height:14px;letter-spacing:1px;${f}`,l,'v')+(v?box(X(6,20),t,20,50,`font-size:${z}px;line-height:20px;${f}`,esc(v),'v'):box(X(15,1),t+11,1,28,'background:currentColor',''));
 const line=(x,v)=>box(X(x,12),0,12,176,`font-size:10px;line-height:12px;letter-spacing:.6px;text-orientation:sideways`,v,'v');
 return`<div class="stub" style="left:${left?0:372}px;top:0;width:88px;height:176px;background:${bg};color:${k};--k:${k}">`+
  (ga(q)?box(X(24,14),0,14,176,`font-size:10px;line-height:14px;letter-spacing:1px;${f}`,'GENERAL ADMISSION','v')+box(X(6,20),0,20,176,`font-size:${z}px;line-height:20px;letter-spacing:1px;${f}`,esc(q.sec),'v'):cell(8,'SEC',q.sec)+cell(63,'ROW',q.row)+cell(118,'SEAT',q.num))+line(left?40:52,`${s.day.slice(0,3)} ${s.mon} ${s.d} ${s.y}`.toUpperCase())+line(left?52:40,esc(s.venue).toUpperCase())+
  box(X(66,16),6,16,164,'',bars(s.k+7,164,16))+'</div>'};
const PRINT={
caesar(s,q){return['--s:#02060f;--k:#0a8cff',
 pic(0,0,372,176,'posters/2023-daniel-caesar-superpowers/648779a766b88d2277ff7cba.webp',465,-23,-3)+
 stub(s,q,{bg:'#0a8cff',k:'#02060f',f:"font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-weight:700;"})]},
kehlani(s,q){const P='art/web/ticket-kehlani.jpg',soft='radial-gradient(closest-side,#000 80%,transparent)';
 return['--s:#e9e6f8;--k:#26358c',pic(88,0,372,176,P,396,-12,-3)+
 pic(168,156,98,26,P,396,-6,-160,mask('linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)'))+pic(376,172,30,6,P,396,-330,-100)+
 stub(s,q,{left:1,bg:'#26358c',k:'#f1effc',f:"font-family:'Patrick Hand SC',cursive;",z:20})+box(94,0,0,176,'border-left:2px dashed #26358c','')]},
kali(s,q){return['--s:#e98a34;--k:#5c0a14',
 box(0,0,372,176,"background:linear-gradient(#df6a22,#eda046 45%,#f5c46c)",'')+
 pic(96,0,276,176,'posters/2023-kali-uchis-red-moon-in-venus/Kali-Uchis-Red-Moon-in-Venus.webp',300,-10,-50,mask('linear-gradient(90deg,transparent 28%,#000 44%)'))+
 ink(14,18,172,43,'art/kali-title.png','#7a0c18')+ink(16,84,132,80,'art/kali-name.png','#7a0c18')+
 stub(s,q,{bg:'#7a0c18',k:'#f3c566',f:"font-family:'Playfair Display',serif;font-style:italic;font-weight:900;"})]},
sza(s,q){const P='posters/2023-sza-sos/GTC204575H_SZA_WEB_New_size_only_1024x576_0-1.jpg';
 return['--s:#0c1f38;--k:#0c1f38',pic(0,0,372,176,P,372,0,-14)+
 pic(26,142,194,24,P,372,-26,-182,mask('linear-gradient(transparent,#000 25%,#000 75%,transparent),linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)')+'-webkit-mask-composite:source-in;mask-composite:intersect')+
 stub(s,q,{bg:'#f4f5f3',k:'#0c1f38',f:"font-family:Graduate,serif;",z:16})]},
doja(s,q){return['--s:#060507;--k:#e00613',
 pic(96,0,276,176,'posters/2023-doja-cat-scarlet/Doja_Cat_for_Scarlet_Tour.webp',300,-10,-6,mask('linear-gradient(90deg,transparent,#000 22%)'))+
 ink(14,86,204,77,'art/doja-title.png','#e00613')+
 stub(s,q,{bg:'#e00613',k:'#0a0808',f:'font-family:Anton,Impact,sans-serif;'})]},
grand(s,q){const G='art/web/ticket-grand.jpg';return['--s:#d9d9d8;--k:#111',
 pic(0,0,23,176,G,350,0,-3,'transform:scaleX(-1);')+pic(22,0,350,176,G,350,0,-3)+
 box(14,14,120,0,"font:700 14px/18px 'Courier Prime',monospace;color:#1a1a1a",'Kendrick Lamar<br>&amp; SZA')+
 stub(s,q,{bg:'#0d0d0d',k:'#f3f2ef',f:"font-family:'Courier Prime',monospace;font-weight:700;"})]},
ariana(s,q){const f="font-family:'Cutive Mono',monospace;",g='background:linear-gradient(90deg,#d9e6e6,#f0ead8 55%,#c9a85e);-webkit-background-clip:text;background-clip:text;color:transparent;';
 return['--s:#1b1e20;--k:#dfe9ea',
 box(88,0,372,176,'background:linear-gradient(90deg,#3a3d3c,#25292a 60%,#15181a)','')+
 pic(236,0,224,176,'art/web/ticket-ariana.jpg',300,-44,-176,mask('linear-gradient(90deg,transparent,#000 30%)'))+
 box(106,38,200,0,`font-size:14px;line-height:18px;${f}color:#dfe9ea`,'ariana grande')+
 box(106,56,220,0,`font-size:20px;line-height:24px;-webkit-text-stroke:.3px #d9d2b4;${f}${g}`,'the eternal<br>sunshine tour')+
 box(106,126,170,0,`font-size:10px;line-height:14px;${f}color:#dfe9ea`,`${s.mon.toLowerCase()}e ${s.d}<br>${esc(s.city).toLowerCase()}, ca`)+box(106,154,170,0,`font-size:10px;line-height:14px;font-style:italic;${f}color:#d0ad62`,`- ${esc(s.venue).toLowerCase()}`)+
 stub(s,q,{left:1,bg:'#8fe3ee',k:'#0e2228',f:f+'font-weight:700;'})]},
octane(s,q){const P='posters/2026-don-toliver-octane/static_vip_1280x1280_dontoliver_2026_national_1770081079.jpg';
 return['--s:#000;--k:#ddd8c8',pic(0,10,372,30,P,372,0,-11)+pic(0,46,372,86,P,372,0,-126)+pic(0,137,372,31,P,372,0,-312)+
 stub(s,q,{bg:'#ddd8c8',k:'#0a0a0a',f:"font-family:Archivo,sans-serif;font-stretch:125%;font-weight:800;",z:16})]},
steve(s,q){return['--s:#07081c;--k:#fff',
 box(88,0,372,176,'background:#07081c','')+
 pic(88,0,162,176,'posters/2026-steve-lacy-oh-yeah/steve-lacy_nov8_3000x1687_sfc.jpg',350,0,-4)+
 pic(264,2,180,173,'art/steve-title.png',180,0,0)+
 stub(s,q,{left:1,bg:'#f0189a',k:'#07081c',f:'font-family:Marcellus,serif;-webkit-text-stroke:.3px;'})]},
weeknd(s,q){
 const cell=(t,k,v)=>box(74,t,14,50,'font-size:10px;line-height:14px;height:50px;letter-spacing:1px',k,'v ex')+(v?box(52,t,22,50,'font-size:20px;line-height:22px;height:50px',esc(v),'v ant'):box(62,t+11,0,28,'border-left:2px solid var(--k)',''));
 const BL=[0,.7,1.6,3],melt=(t,w,z,txt,at)=>box(204-w/2,t,w+20,0,`height:${z+12}px;line-height:${z+12}px;font-size:${z}px;isolation:isolate`,BL.map((b,i)=>
  `<span class="melt" style="--m:linear-gradient(90deg,${at.map((p,j)=>[p,i===j?1:0]).sort((a,b)=>a[0]-b[0]).map(([p,o])=>`rgba(0,0,0,${o}) ${p}%`).join()})${b?`;filter:blur(${b}px)`:''}">${txt}</span>`).join(''),'c ant');
 return['--s:#f0edda;--k:#0d0c0a',
 box(318,0,142,176,'background:url(posters/2025-the-weeknd-after-hours-til-dawn/stand-in-large.jpg) 0 40%/cover;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%);mask-image:linear-gradient(90deg,transparent,#000 12%)','')+
 box(6,6,28,164,'',bars(s.k+7,164))+box(36,0,14,176,'font-size:10px;line-height:14px;letter-spacing:.8px;text-orientation:sideways',`${s.day.slice(0,3)} ${s.mon} ${s.d} ${s.y} · ${esc(s.venue)}`.toUpperCase(),'v')+
 cell(8,'SEC',q.sec)+cell(63,'ROW',q.row)+cell(118,'SEAT',q.num)+box(94,0,3,176,'background:var(--k)','')+
 box(104,26,220,0,'font-size:12px;line-height:16px;letter-spacing:5px;text-indent:5px','THE WEEKND','c ex')+
 melt(38,206,44,'AFTER HOURS',[34,24,14,5])+melt(80,150,44,'TIL DAWN',[52,65,77,89])+
 box(104,136,220,0,'font-size:10px;line-height:16px;letter-spacing:3px;text-indent:3px;font-weight:600',`${s.y} STADIUM TOUR`,'c ex')]}};
const printed=s=>{const k=n(s).style||s.st;return k==='C'&&PRINT[s.o.e]};
const vin=(s,p='bone',d='blue')=>{const o=s.st==='C'?{}:s.o,b=o.b||DYE[d];return[`--s:${o.s||PAPER[p]};--k:#2a2523;--b:${b}`,b]};
const FACE={
A(s,q){const b=vin(s)[1],v=`--s:${PAPER.white};--k:#2a2523;--b:${b}`,j=(rnd(s.k+3)()*4-2).toFixed(1);return[v,
 box(0,0,10,176,`background:${b}`,'')+box(94,0,0,176,'border-left:2px dashed #8f918c','')+
 box(18,16,72,0,`font-size:14px;line-height:23px`,`${s.mon}${String(s.d).padStart(2,'0')}<br>${s.y}<br>${ga(q)?esc(q.sec).replace(' ','<br>')+'<br>':`${seat('SEC',q.sec)}<br>${seat('ROW',q.row)}<br>${seat('SEAT',q.num)}<br>`}${no(s)}`,'mono')+
 box(106,14,236,0,'font-size:14px',ga(q)?'GENERAL ADMISSION':`${seat('SEC',q.sec)}&nbsp; ${seat('ROW',q.row)}&nbsp; ${seat('SEAT',q.num)}`,'mono c')+
 fit(106,42,236,28,s.artist.toUpperCase(),'mono c',`margin-left:${j}px;`)+fit(106,78,236,16,s.tour.toUpperCase(),'mono c')+fit(106,99,236,16,s.venue.toUpperCase(),'mono c')+fit(106,118,236,14,s.city.toUpperCase()+(s.guest?'':' CA'),'mono c')+
 box(106,144,236,0,'font-size:20px;line-height:20px',`${s.day.slice(0,3).toUpperCase()} ${s.mon} ${s.d} ${s.y}`,'mono c')+
 box(354,0,0,176,'border-left:2px dashed #8f918c','')+box(368,14,36,148,'','','bar')+box(420,0,40,176,`background:${b};color:#fff;font-size:16px;line-height:36px;letter-spacing:1px`,'ADMIT ONE','v')]},
B1(s,q){const[v,b]=vin(s,'cream','rust');return[v,
 box(14,14,92,148,`background:${b};color:#fff6e0`,'')+box(14,24,92,0,'font-size:20px;letter-spacing:2px;color:#fff6e0',s.mon,'c')+box(14,50,92,0,'font-size:44px;line-height:62px;color:#fff6e0',s.d,'c slab')+box(14,124,92,0,'font-size:20px;letter-spacing:2px;color:#fff6e0',s.y,'c')+
 fit(118,14,236,14,`${s.venue}, ${s.city}`.toUpperCase(),'c')+fit(118,38,236,36,s.artist,'c slab')+fit(118,82,236,16,s.tour,'c')+
 box(124,114,224,0,'border-top:2px solid var(--k)','')+box(118,122,236,0,'font-size:14px;line-height:21px',`${s.day.toUpperCase()} EVE.<br>GOOD THIS DATE ONLY`,'c')+
 box(362,0,0,176,'border-left:3px dotted var(--k);opacity:.45','')+box(368,0,86,176,'font-size:16px;line-height:28px',`ADMIT ONE<br><span style="font-size:14px;color:${b}">${ga(q)?(/floor/i.test(q.sec)?'GENERAL ADM. FLOOR':'GENERAL ADMISSION'):`${seat('SEC',q.sec)} · ${seat('ROW',q.row)} · ${seat('SEAT',q.num)}`}</span><br>${no(s)}`,'v')]},
B2(s,q){const[v]=vin(s,'rose','red');return[v,
 fit(12,14,328,14,`${s.venue}, ${s.city}`.toUpperCase(),'c')+fit(12,38,328,36,s.artist,'c','color:var(--b);')+fit(12,88,328,16,s.tour,'c')+
 box(26,114,300,5,'border-top:3px solid var(--b);border-bottom:1px solid var(--b)','')+box(12,122,328,0,'font-size:20px;letter-spacing:1px',`${s.day.toUpperCase()}, ${s.mon} ${s.d}, ${s.y}`,'c')+box(12,152,328,0,'font-size:14px','To be retained by the holder','c')+
 box(350,0,0,176,'border-left:2px dashed var(--k);opacity:.5','')+box(352,14,104,0,'font-size:14px',ga(q)?esc(q.sec):seat('SEC',q.sec),'c')+box(352,36,104,0,'font-size:44px;line-height:50px;color:var(--b)',s.d,'c slab')+box(352,88,104,0,'font-size:16px',`${s.mon} ${s.y}`,'c')+box(352,116,104,0,'font-size:14px;line-height:21px',ga(q)?'GENERAL<br>ADMISSION':`${seat('ROW',q.row)}<br>${seat('SEAT',q.num)}`,'c')]},
B3(s,q){const[v,b]=vin(s,'bone','red');return[v,
 box(6,0,36,176,`font-size:28px;line-height:36px;color:${b};letter-spacing:1px`,'ADMIT ONE','v ant')+box(44,0,28,176,'font-size:16px;line-height:28px',no(s),'v')+box(80,12,0,152,'border-left:2px solid var(--k)','')+
 fit(90,7,276,36,s.artist.toUpperCase(),'c ant')+box(90,53,276,25,'border-top:2px solid var(--k);border-bottom:2px solid var(--k)','')+fit(90,55,276,16,`${s.venue}, ${s.city}`,'c')+
 box(90,81,96,0,'font-size:16px',s.mon,'c')+box(90,100,96,0,'font-size:44px;line-height:50px',s.d,'c slab')+box(90,152,96,0,'font-size:14px',s.y,'c')+box(194,88,0,76,'border-left:2px solid var(--k)','')+
 fit(200,86,166,16,s.tour,'c')+box(200,112,166,0,`font-size:28px;line-height:32px;color:${b}`,s.day.toUpperCase(),'c ant')+box(200,148,166,0,'font-size:14px',ga(q)?'GENERAL ADMISSION':`${seat('ROW',q.row)} &nbsp;${seat('SEAT',q.num)}`,'c')+
 box(374,0,0,176,'border-left:3px dotted var(--k);opacity:.45','')+box(382,0,28,176,'font-size:16px;line-height:28px',ga(q)?esc(q.sec):seat('SEC',q.sec),'v')+box(414,0,36,176,`font-size:28px;line-height:36px;color:${b};letter-spacing:1px`,'ADMIT ONE','v ant')]},
C(s,q){if(printed(s))return PRINT[s.o.e](s,q);const o=s.st==='C'?s.o:{a:'rays',s:'#ffd447',k:'#1b2f5e',t:'#fff',f:'Anton'},w=s.artist.split(' '),two=w.length>1&&s.artist.length>9,L=two?(w.length>2?[w.slice(0,2).join(' '),w.slice(2).join(' ')]:w):[s.artist];
 const x=`color:${o.t};font-family:'${o.f}',Impact,serif;${o.f[0]==='P'?'font-weight:900;font-style:italic;':''}`;
 return[`--s:${o.s};--k:${o.k}`,`<svg style="left:0;top:0" width="330" height="176" viewBox="0 0 330 176" aria-hidden="true">${ART[o.a]()}</svg>`+
 L.map((l,i)=>fit(16,12+i*41,i||!two?170:190,L.length>1?36:50,o.f==='Anton'?l.toUpperCase():l,'',x)).join('')+
 (o.t==='#7a1f2b'?'':box(0,136,330,40,'background:rgba(0,0,0,.42)',''))+fit(16,140,298,17,s.tour,'',`color:${o.t};`)+
 box(330,0,0,176,'border-left:3px dotted var(--k);opacity:.6','')+box(344,10,0,0,'font-size:30px;line-height:36px',`${s.mon} ${s.d}`,'ant')+box(344,48,0,0,'font-size:15px',`${s.day.slice(0,3)}, ${s.y}`)+fit(344,68,106,15,s.venue,'')+box(344,88,0,0,'font-size:15px',s.city)+fit(344,110,102,14,ga(q)?'GENERAL ADMISSION':`ROW ${q.row||'___'} SEAT ${q.num||'___'}`,'')+
 box(344,136,100,28,'background:repeating-linear-gradient(90deg,var(--k) 0 2px,transparent 2px 4px,var(--k) 4px 5px,transparent 5px 9px,var(--k) 9px 12px,transparent 12px 14px)','')]}};
const front=s=>{const q=n(s),k=FACE[q.style]?q.style:s.st,[v,h]=FACE[k](s,q);return`<div class="sh"></div><div class="p${printed(s)?'':' vin'}" style="${v};${printed(s)?'':`clip-path:polygon(${jag(s,1)})`}">${h}${printed(s)?'':age(s)}</div>`};
const rear=s=>{const q=n(s),l=(k,v)=>v||OWNER?`${k} ${v?esc(v):'<i>____________</i>'}<br>`:'';return`<div class="sh"></div><div class="p back" style="${printed(s)?'':`clip-path:polygon(${jag(s,1)})`}">`+
 box(20,10,420,134,'',`${l('went with',q.who)}${l('favorite song:',q.song)}${q.rate?STAR.repeat(q.rate)+'<br>':''}${esc(q.memo)}`,'hand')+box(20,150,420,0,'font-size:14px',`${esc(s.artist)}, ${esc(s.venue)}, ${s.mon} ${s.d} ${s.y}. ${no(s)}`)+age(s)+'</div>'};
const MIX=[['cream','rust'],['rose','red'],['sky','blue'],['lilac','violet'],['gold','olive'],['cream','teal'],['bone','plum']];
const guest=(v={})=>{let[y,m,d]=(v.date||'').split('-').map(Number),D=new Date(y,m-1,d);if(!(y>=1900)){D=new Date;y=D.getFullYear();m=D.getMonth()+1;d=D.getDate()}const[p,b]=MIX[v.mix||0],day=o=>D.toLocaleString('en-US',o);
 return{guest:1,i:0,id:'guest',k:y+m*31+d,y,m,d,artist:v.artist||'Artist Name',tour:v.tour||(v.artist?'Live in Concert':'Tour Name'),venue:v.venue||'Venue',city:v.city||'City',st:FACE[v.st]&&v.st!=='C'?v.st:'B1',o:{s:PAPER[p],b:DYE[b]},q:v.sec||v.row||v.num?{sec:v.sec.replace(/^floor$/i,'FLR'),row:v.row,num:v.num}:{sec:'GA'},
  mon:day({month:'short'}).toUpperCase(),day:day({weekday:'long'}),long:day({weekday:'long',month:'long',day:'numeric',year:'numeric'})}};
const pen=el=>el.querySelectorAll('.hand').forEach(e=>{if(!e.clientHeight)return;for(let z=24;z>=12;z-=2){e.style.fontSize=z+'px';if(e.scrollHeight<=e.clientHeight+1)break}});
const shrink=el=>{pen(el);el.querySelectorAll('.fit').forEach(e=>{const w=+e.dataset.w,z=+e.dataset.s;e.style.fontSize=z+'px';e.style.transform='';const r=e.offsetWidth;if(r>w){const f=z*w/r*.98;e.style.fontSize=Math.max(10,e.closest('.vin')?Math.floor(f/2)*2:f)+'px';
 const o=e.offsetWidth;if(o>w){e.style.display='inline-block';e.style.transformOrigin='0 0';e.style.transform=`scaleX(${w/o})`}}})};
const KEEP=new Map(),READY=new Set();
const warm=u=>{if(!KEEP.has(u)){const m=new Image();m.src=u;KEEP.set(u,m.decode().catch(()=>{}).then(()=>READY.add(u)));KEEP.get(u).img=m}return KEEP.get(u)};
const opens=a=>{const p=window.ARTISTS?.[a];if(!p)return[];const w=innerWidth;return[w<900&&!(p.mid&&w>=600)&&p.herom||p.hero,p.name].filter(Boolean).map(u=>new URL(u,document.baseURI).href)};
{const to=e=>{const l=e.target.closest?.('a[href*="artist.html?a="]');return l&&[l,opens(new URL(l.href).searchParams.get('a'))]};
for(const k of['pointerover','pointerdown','focusin'])document.addEventListener(k,e=>to(e)?.[1].forEach(warm),{passive:true});
document.addEventListener('click',e=>{const x=to(e);if(!x||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||x[1].every(u=>READY.has(u)))return;e.preventDefault();Promise.race([Promise.all(x[1].map(warm)),new Promise(r=>setTimeout(r,400))]).then(()=>location.href=x[0].href)})}
