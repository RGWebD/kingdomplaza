(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* intro doors */
const intro=$('[data-intro]');
if(intro){let seen=false;try{seen=sessionStorage.getItem('kp-doors')}catch(e){}
 if(RM||seen){intro.remove()}else{try{sessionStorage.setItem('kp-doors','1')}catch(e){}
  intro.hidden=false;document.documentElement.style.overflow='hidden';requestAnimationFrame(()=>intro.classList.add('go'));
  let done=false;const end=()=>{if(done)return;done=true;intro.classList.add('out');document.documentElement.style.overflow='';setTimeout(()=>intro.remove(),460);removeEventListener('keydown',end)};
  intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300)}}
/* scroll meter + mobile bar */
const mbar=$('.mbar');let tick=false;
const onS=()=>{const h=document.documentElement;const sp=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);h.style.setProperty('--sp',sp.toFixed(4));if(mbar)mbar.classList.toggle('show',h.scrollTop>380);esc();tick=false};
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onS)}},{passive:true});
/* nav dropdown */
const dd=$('[data-dd]');
if(dd){const btn=$('.dd-btn',dd),panel=$('.dd-panel',dd),links=$$('a',panel);let t;
 const set=o=>{dd.classList.toggle('open',o);btn.setAttribute('aria-expanded',o)};
 const hov=matchMedia('(hover:hover)').matches;
 if(hov){dd.addEventListener('mouseenter',()=>{clearTimeout(t);set(true)});dd.addEventListener('mouseleave',()=>{t=setTimeout(()=>set(false),180)})}
 let sup=false;dd.addEventListener('focusin',e=>{if(!sup&&e.target.matches(':focus-visible'))set(true)});
 dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))set(false)});
 btn.addEventListener('click',()=>{const o=btn.getAttribute('aria-expanded')!=='true';set(o);if(o)links[0].focus()});
 dd.addEventListener('keydown',e=>{const i=links.indexOf(document.activeElement);
  if(e.key==='Escape'){set(false);sup=true;btn.focus();sup=false;e.preventDefault()}
  else if(e.key==='ArrowDown'){e.preventDefault();set(true);links[(i+1)%links.length].focus()}
  else if(e.key==='ArrowUp'){e.preventDefault();set(true);links[i<=0?links.length-1:i-1].focus()}
  else if(e.key==='Home'&&i>=0){e.preventDefault();links[0].focus()}else if(e.key==='End'&&i>=0){e.preventDefault();links[links.length-1].focus()}});
 document.addEventListener('click',e=>{if(!dd.contains(e.target))set(false)})}
/* mobile menu */
const bg=$('.burger'),mn=$('#mnav');
if(bg&&mn){const place=()=>{mn.style.top=Math.max(0,$('.hdr').getBoundingClientRect().bottom)+'px'};
 const set=o=>{bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mn.classList.toggle('open',o);if(o)place()};
 bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));
 addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){set(false);bg.focus()}});
 $$('a',mn).forEach(a=>a.addEventListener('click',()=>set(false)));
 const acc=$('.acc',mn),sub=$('#msub');acc.addEventListener('click',()=>{const o=acc.getAttribute('aria-expanded')!=='true';acc.setAttribute('aria-expanded',o);sub.hidden=!o});}
/* reveals */
const rv=$$('[data-r]');
if(RM||!('IntersectionObserver' in window))rv.forEach(e=>e.classList.add('in'));
else{const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});rv.forEach(e=>io.observe(e))}
/* hero signs light up */
const signs=$$('.sign');signs.forEach((s,i)=>RM?s.classList.add('lit'):setTimeout(()=>s.classList.add('lit'),(intro&&intro.isConnected?2300:300)+i*420));
/* split-flap */
const flaps=$$('[data-flap]');const chars='0123456789';
const runFlap=row=>{$$('.fl',row).forEach((c,ci)=>{const v=c.dataset.v;if(!/\d/.test(v)){c.textContent=v;return}let n=8+ci*3;const it=setInterval(()=>{if(--n<=0){clearInterval(it);c.textContent=v;c.classList.remove('flip');return}c.textContent=chars[(Math.random()*10)|0];c.classList.remove('flip');void c.offsetWidth;c.classList.add('flip')},70)})};
if(!RM&&'IntersectionObserver' in window){const fo=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){runFlap(en.target);fo.unobserve(en.target)}}),{threshold:.4});flaps.forEach(f=>fo.observe(f))}
/* escalator */
function esc(){$$('[data-esc]').forEach(el=>{const r=el.getBoundingClientRect(),vh=innerHeight;const q=Math.min(1,Math.max(0,(vh*.7-r.top)/r.height));el.style.setProperty('--q',RM?1:q.toFixed(3));$$('.step',el).forEach(s=>{if(RM||s.getBoundingClientRect().top<vh*.78)s.classList.add('on')})})}
esc();onS();
/* kiosk */
const K=$('[data-kiosk]');
if(K){const tabs=$$('.k-tab',K),pans=$$('.k-pan',K),units=$$('g.u',K),rt=$('#kroute',K),inp=$('[data-ksearch]',K);let auto=!RM,timer,idx=0;
 const route=d=>{const [x,y]=d.split(',').map(Number);const cy=212;const p=`M320 418 L320 ${cy} L${x} ${cy} L${x} ${y}`;rt.setAttribute('d',p);const L=rt.getTotalLength();rt.style.setProperty('--L',L);rt.classList.remove('go');if(RM){rt.classList.add('go');return}void rt.getBoundingClientRect();requestAnimationFrame(()=>rt.classList.add('go'))};
 const sel=(i,focus)=>{idx=i;tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});pans.forEach((p,j)=>{p.hidden=j!==i;if(j===i)$$('img',p).forEach(im=>im.loading='eager')});const k=tabs[i].dataset.k;units.forEach(u=>u.classList.toggle('on',u.dataset.k===k));route(tabs[i].dataset.door);if(focus)tabs[i].focus()};
 const stop=()=>{auto=false;clearInterval(timer)};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>{stop();sel(i)});t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowDown'||e.key==='ArrowRight')n=(i+1)%tabs.length;if(e.key==='ArrowUp'||e.key==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;if(e.key==='Home')n=0;if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();stop();sel(n,true)}})});
 units.forEach(u=>u.addEventListener('click',()=>{stop();sel(tabs.findIndex(t=>t.dataset.k===u.dataset.k))}));
 inp.addEventListener('input',()=>{stop();const q=inp.value.trim().toLowerCase();let first=-1;tabs.forEach((t,i)=>{const m=!q||q.split(/\s+/).every(w=>t.dataset.kw.includes(w));t.classList.toggle('nomatch',!m);units.find(u=>u.dataset.k===t.dataset.k).classList.toggle('dim',!m);if(m&&first<0)first=i});if(q&&first>=0)sel(first)});
 inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();const t=tabs.find(t=>!t.classList.contains('nomatch'));if(t)t.focus()}});
 K.addEventListener('pointerenter',()=>{if(auto)clearInterval(timer)});K.addEventListener('pointerleave',()=>{if(auto)start()});
 const start=()=>{clearInterval(timer);timer=setInterval(()=>{if(document.hidden)return;sel((idx+1)%tabs.length)},4800)};
 sel(0);if(auto&&'IntersectionObserver' in window){new IntersectionObserver(es=>es.forEach(en=>{if(!auto)return;if(en.isIntersecting)start();else clearInterval(timer)}),{threshold:.3}).observe(K)}}
/* seat maps */
$$('[data-seatmap]').forEach(sm=>{const bs=$$('.seat.b',sm),ts=$$('.seat.t',sm),tb=$('[data-tables]',sm),cnt=$('[data-count]',sm),lab=$('[data-clab]',sm),btns=$$('[data-set]',sm);
 const set=m=>{btns.forEach(b=>b.setAttribute('aria-pressed',b.dataset.set===m));const on=m==='b'?bs:ts,off=m==='b'?ts:bs;off.forEach(s=>s.classList.add('off'));on.forEach((s,i)=>{if(RM)s.classList.remove('off');else setTimeout(()=>s.classList.remove('off'),i*4)});tb.style.opacity=m==='b'?1:0;cnt.textContent=m==='b'?'180':'200';lab.textContent=m==='b'?'guests seated at tables':'guests in theater rows'};
 btns.forEach(b=>b.addEventListener('click',()=>set(b.dataset.set)))});
/* king pins lane */
const lane=$('[data-lane]');
if(lane){const tabs=$$('[role=tab]',lane),pans=$$('[role=tabpanel]',lane),alley=$('.alley',lane),ball=$('.ball',lane);
 const bowl=()=>{if(RM)return;alley.classList.remove('hit');ball.classList.remove('roll');void ball.offsetWidth;ball.classList.add('roll');setTimeout(()=>alley.classList.add('hit'),820);setTimeout(()=>{alley.classList.remove('hit');ball.classList.remove('roll')},2600)};
 const sel=(i,f)=>{tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});pans.forEach((p,j)=>p.hidden=j!==i);if(f)tabs[i].focus();bowl()};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight')n=(i+1)%tabs.length;if(e.key==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;if(n!==null){e.preventDefault();sel(n,true)}})})}
/* forms -> mailto */
const mk=(form,build)=>{const out=$('[data-out]',form),mail=$('[data-mail]',form);const up=()=>{const r=build(new FormData(form));out.textContent=r.preview;mail.href=r.href};form.addEventListener('input',up);form.addEventListener('change',up);up()};
const plan=$('[data-plan]');if(plan)mk(plan,f=>{const g=f.get('guests')||'?',d=f.get('date')||'flexible',n=f.get('name')||'';const body=`Hello! I'd like to plan an event at Kingdom Plaza.\n\nEvent: ${f.get('type')}\nRoom: ${f.get('room')}\nGuests: ${g}\nPreferred date: ${d}\nCatering: ${f.get('cater')}\n\nPlease send rates and open dates.\n${n}`;return{preview:`${f.get('type')} · ${f.get('room')} · ${g} guests · ${d} · ${f.get('cater')}`,href:`mailto:events@tphcdec.org?subject=${encodeURIComponent('Event inquiry: '+f.get('type'))}&body=${encodeURIComponent(body)}`}});
const lease=$('[data-lease]');if(lease)mk(lease,f=>{const b=f.get('biz')||'My business',n=f.get('name')||'';const body=`Hello! I'm interested in space at Kingdom Plaza.\n\nBusiness: ${b}\nType: ${f.get('kind')}\nLooking for: ${f.get('space')}\nTimeline: ${f.get('when')}\n\n${n}`;return{preview:`${b} · ${f.get('kind')} · ${f.get('space')} · ${f.get('when')}`,href:`mailto:contact@tphcdec.org?subject=${encodeURIComponent('Leasing inquiry: '+b)}&body=${encodeURIComponent(body)}`}});
const bc=$('[data-bc]');if(bc){const out=$('[data-out]',bc);bc.addEventListener('change',()=>{const v=$$('input:checked',bc).map(i=>i.value);out.textContent=v.length?'When you call, ask the Business Center about: '+v.join('; ')+'.':'Pick a topic above.'})}
const tk=$('[data-ticket]');if(tk){const c=$('[data-tcount]',tk),m=$('[data-tmail]',tk);const up=()=>{const v=$$('input:checked',tk).map(i=>i.value);c.textContent=v.length+(v.length===1?' item':' items');const g=$('[data-tguests]',tk).value,n=$('[data-tname]',tk).value;m.href=`mailto:events@tphcdec.org?subject=${encodeURIComponent('Soul Food Bistro catering')}&body=${encodeURIComponent(`Hello! I'd like to ask about:\n- ${v.join('\n- ')||'Catering'}\n\nGuests: ${g||'?'}\n${n}`)}`};tk.addEventListener('input',up);tk.addEventListener('change',up);up()}
/* easter egg: STRIKE */
let buf='';addEventListener('keydown',e=>{if(e.target.matches&&e.target.matches('input,textarea,select'))return;buf=(buf+e.key.toUpperCase()).slice(-6);if(buf==='STRIKE'){buf='';const s=document.createElement('div');s.className='strike';s.setAttribute('role','status');const pins=[[70,40,30,-20,80],[54,26,20,-40,-70],[54,54,26,30,90],[38,12,10,-50,-110],[38,40,22,8,120],[38,68,16,40,-80],[22,0,6,-46,60],[22,26,14,-18,-140],[22,52,12,22,100],[22,78,8,40,-60]].map(([x,y,a,b,c])=>`<span class="pin" style="left:${x}px;top:${y}px;--tx:${a}px;--ty:${b}px;--tr:${c}deg"></span>`).join('');
 s.innerHTML=(RM?'':'<span class="ball"></span>')+`<span class="pins">${pins}</span><span class="bang">STRIKE!</span>`;document.body.appendChild(s);setTimeout(()=>s.classList.add('hit'),RM?50:950);setTimeout(()=>s.remove(),4000)}});
})();
