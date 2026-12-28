{
const API='https://itunes.apple.com/',PLAY='<svg viewBox="0 0 20 20" aria-hidden="true"><path class="go" d="M6 3.6l10 6.4-10 6.4z"/><path class="stop" d="M5.6 4h3v12h-3zM11.4 4h3v12h-3z"/></svg>';
const get=async(path,q)=>{const u=API+path+'?'+new URLSearchParams({country:'US',...q});try{const c=sessionStorage.getItem('s3'+u);if(c)return JSON.parse(c)}catch{}
 const r=await fetch(u);if(!r.ok)throw 0;const l=(await r.json()).results.filter(x=>x.previewUrl).map(x=>({title:x.trackName,artist:x.artistName,url:x.previewUrl,art:x.artworkUrl100.replace('100x100','200x200'),link:x.trackViewUrl,id:x.trackId}));try{sessionStorage.setItem('s3'+u,JSON.stringify(l))}catch{}return l};
const flat=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/&/g,'and').replace(/\s*[([](feat|ft|with)\b.*$/,'').replace(/[^\p{L}\p{N}]/gu,'');
const ALT=/\b(mixed|remix|live|sped up|slowed|instrumental|a cappella|acoustic|edit|karaoke)\b/i;
let book;const index=()=>book??=fetch('songs.json').then(r=>r.json()).then(l=>{for(const a in l)l[a]=Object.fromEntries(Object.entries(l[a]).map(([t,id])=>[flat(t),id]));return l}).catch(()=>(book=null,{}));
const parts=t=>t.includes(' / ')?[t,...t.split(' / ')]:[t];
const known=(l,who,t)=>{for(const p of parts(t))for(const a of who){const id=l[a]?.[flat(p)];if(id)return id}};
const find=async(artist,title)=>{const id=known(await index(),[artist],title);if(id){const x=(await get('lookup',{id}))[0];if(x)return x}
 for(const p of parts(title)){const t=flat(p),x=t&&(await get('search',{term:`${artist} ${p}`,entity:'song',limit:25})).find(x=>flat(x.title)===t&&flat(x.artist).includes(flat(artist))&&(ALT.test(p)||!ALT.test(x.title)));if(x)return x}
 return null};
const au=new Audio();au.preload='none';let on=null;
const off=()=>{au.pause();if(on){on.classList.remove('on');on.style.removeProperty('--p');on.setAttribute('aria-pressed','false')}on=null};
const play=(b,x)=>{if(on===b)return off();off();on=b;b.classList.add('on');b.setAttribute('aria-pressed','true');au.src=x.url;au.play().catch(()=>{if(on===b)off()})};
au.ontimeupdate=()=>on?.style.setProperty('--p',au.duration?au.currentTime/au.duration:0);au.onended=off;au.onerror=()=>on&&off();
window.quiet=off;
window.feature=async(el,artist)=>{let x=null;try{x=(await get('lookup',{id:SONGS[artist]}))[0]}catch{}
 el.hidden=!x;if(!x)return;const t=esc(x.title.replace(/\s*[([](feat|ft|with)\b.*$/i,''));
 el.innerHTML=`<button class="cover" aria-pressed="false" aria-label="Play a preview of ${t}" style="background-image:url('${esc(x.art)}')">${PLAY}</button><p><b>${t}</b><a href="${esc(x.link)}" target="_blank" rel="noopener">Listen on Apple Music</a></p>`;
 el.firstChild.onclick=e=>play(e.currentTarget,x)};
let now=0;
window.setlist=async(el,s)=>{const me=++now;if(on&&el.contains(on))off();
 const home='https://www.setlist.fm/search?query='+encodeURIComponent(`${s.artist} ${s.venue} ${s.y}`),say=(t,a)=>{el.hidden=false;el.innerHTML=`<h3>Setlist</h3><p class="note">${t}${a?` <a href="${esc(home)}" target="_blank" rel="noopener">${a}</a>`:''}</p>`};
 const hers=window.SETLISTS?.[s.id];if(hers===null)el.hidden=true;else say('Looking up the setlist');let r;const date=[s.y,s.m,s.d].map(v=>String(v).padStart(2,'0')).join('-');
 if(hers)r={status:'ok',lists:[{artist:s.artist,sets:[{name:'',encore:0,songs:hers.map(name=>({name,cover:''}))}]}]};
 else try{r=await(await fetch(/^(.*\.?localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname)?'/api/setlist?'+new URLSearchParams({artist:s.artist,date}):HELPER+'?show='+s.id)).json()}catch{r={status:'error'}}
 if(me!==now)return;if(r.status==='none'||hers===null&&r.status!=='ok'){el.hidden=true;return}
 if(r.status!=='ok')return say({badkey:'setlist.fm did not accept the key.',error:'The setlist could not be loaded.'}[r.status]||'','Find it on setlist.fm');
 const own=s.artist.split(' & ').map(flat);let c=0;const lists=r.lists.filter(l=>l.sets.length),total=lists.flatMap(l=>l.sets.flatMap(x=>x.songs)).filter(g=>!g.tape).length;
 el.hidden=false;el.innerHTML=`<h3>Setlist<small>${total} songs</small></h3><div class="songs">`+lists.map(l=>(lists.length>1?`<h4>${esc(l.artist)}</h4>`:'')+l.sets.map(x=>(x.encore?`<h4>Encore</h4>`:x.name?`<h4>${esc(x.name.replace(/:$/,''))}</h4>`:'')+x.songs.map(g=>{const note=[g.with&&'with '+g.with,g.cover&&!own.includes(flat(g.cover))&&g.cover+' cover',g.tape&&'played on tape'].filter(Boolean).join(', ');
  return`<div class="sg"><button data-t="${esc(g.name)}" data-a="${esc(l.artist)}" data-c="${esc(g.cover)}" aria-pressed="false"><i>${g.tape?'':++c}</i><span>${esc(g.name)}${note?`<small>${esc(note)}</small>`:''}</span>${PLAY}</button></div>`}).join('')).join('')).join('')+`</div>`+
  (hers?'<p class="note">Setlist added by hand</p>':`<p class="note">Source: ${lists.map(l=>`<a href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.artist)} setlist on setlist.fm</a>`).join(', ')}</p>`);
 const box=el.querySelector('.songs'),rows=[...box.children],many=rows.length>14,who=s.artist.split(' & ');
 const split=()=>{const v=rows.slice(0,box.classList.contains('short')?10:rows.length);let n=Math.ceil(v.length/2);while(v[n-1]?.tagName==='H4'&&n<v.length)n++;box.style.setProperty('--n',n)};
 const ready=(async()=>{const l=await index(),want=new Map();box.querySelectorAll('button').forEach(b=>{const id=known(l,who,b.dataset.t);if(id)want.set(b,id)});if(!want.size)return;
  const got=new Map((await get('lookup',{id:[...new Set(want.values())].join(',')})).map(x=>[x.id,x]));want.forEach((id,b)=>b.song=got.get(id))})().catch(()=>{});
 const tell=(b,t)=>{b.querySelector('.told')?.remove();if(t)b.querySelector('span').insertAdjacentHTML('beforeend',`<small class="told">${t}</small>`)};
 if(many){box.classList.add('short');const m=document.createElement('button');m.className='more';const label=()=>{const s=box.classList.contains('short');m.textContent=s?`Show all ${total} songs`:'Show less';m.setAttribute('aria-expanded',!s);split()};label();
  m.onclick=()=>{const s=box.classList.toggle('short');label();if(s){if(on&&box.contains(on)&&!on.offsetParent)off();const h=el.querySelector('h3');if(h.getBoundingClientRect().top<0){h.style.scrollMarginTop='24px';h.scrollIntoView({block:'start'})}}};box.after(m)}else split();
 box.onclick=async e=>{const b=e.target.closest('button');if(!b||b.classList.contains('none'))return;if(on===b)return off();
  tell(b);if(!b.song){b.classList.add('wait');let x=null,busy=false;await ready;x=b.song;
   try{for(const a of new Set([b.dataset.c,...who]))if(!x&&a)x=await find(a,b.dataset.t)}catch{busy=true}
   b.classList.remove('wait');if(!b.isConnected)return;b.song=x;
   if(!x){if(!busy)b.classList.add('none');tell(b,busy?'Apple is busy. Try again in a minute':'No preview for this one');return}}
  if(!b.nextElementSibling)b.insertAdjacentHTML('afterend',`<a href="${esc(b.song.link)}" target="_blank" rel="noopener">Apple Music</a>`);
  play(b,b.song)}};
}
