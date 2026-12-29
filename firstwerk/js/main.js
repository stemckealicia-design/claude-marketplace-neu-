const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const ruhig=matchMedia('(prefers-reduced-motion:reduce)'), klemm=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));

/* Ein gemeinsamer Scroll-Takt */
const takte=[]; let wartet=false;
const lauf=()=>{wartet=false; takte.forEach(f=>f())};
const melde=()=>{if(!wartet){wartet=true;requestAnimationFrame(lauf)}};
addEventListener('scroll',melde,{passive:true}); addEventListener('resize',melde); addEventListener('load',melde);

/* Kopf, Leiste, Menü */
{
  const kopf=$('.kopf'), leiste=$('.leiste'), termin=$('#termin'), menue=$('.menue'); let alt=scrollY;
  takte.push(()=>{
    const y=scrollY, runter=y>alt+4, rauf=y<alt-4;
    kopf.classList.toggle('fest',y>40);
    if(runter&&y>320) kopf.classList.add('weg'); else if(rauf||y<=320) kopf.classList.remove('weg');
    if(runter||rauf) alt=y;
    const t=termin?.getBoundingClientRect();
    leiste?.classList.toggle('weg',y<innerHeight*.7||!!(t&&t.top<innerHeight*.6));
  });
  $('.menue-auf').addEventListener('click',()=>menue.showModal());
  $('.menue-zu').addEventListener('click',()=>menue.close());
  menue.addEventListener('click',e=>{if(e.target.closest('a'))menue.close()});
  matchMedia('(min-width:1001px)').addEventListener('change',()=>menue.close());
}

/* Der Weg des Wassers: der Tropfen läuft mit dem Scrollen vom First bis zum Pflaster */
const haus=$('.haus');
if(haus){
  const tropfen=$('.tropfen'), huegel=$('.huegel img'), N=360; let st, ziel=0, jetzt=null, dreht=false;
  const messen=()=>{
    const svg=$$('.wasser',haus).find(s=>getComputedStyle(s).display!=='none'), p=$('.glanz',svg), nass=$('.nass',svg);
    nass.setAttribute('d',p.getAttribute('d'));
    const L=p.getTotalLength(), [,,vw,vh]=svg.getAttribute('viewBox').split(' ').map(Number), b=haus.getBoundingClientRect();
    /* waagerechte Strecken (Rinne) zählen anteilig, damit der Tropfen dort nicht springt */
    const pts=[]; let k=0, v;
    for(let i=0;i<=N;i++){const q=p.getPointAtLength(L*i/N), x=q.x/vw*b.width, y=q.y/vh*b.height; if(v)k+=Math.max(0,y-v.y)+Math.abs(x-v.x)*.3; pts.push(v={x,y,k})}
    st={pts,y0:pts[0].y,dy:pts[N].y-pts[0].y,K:k,svg};
    $$('path',svg).forEach(e=>{e.setAttribute('pathLength',1);e.style.strokeDasharray='1 1'});
  };
  const male=()=>{
    const {pts,K}=st, k=jetzt*K; let a=0,b=N; while(a<b-1){const m=a+b>>1; pts[m].k<k?a=m:b=m}
    const f=klemm((k-pts[a].k)/((pts[b].k-pts[a].k)||1)), t=(a+f)/N;
    tropfen.style.transform=`translate(${pts[a].x+(pts[b].x-pts[a].x)*f}px,${pts[a].y+(pts[b].y-pts[a].y)*f}px)`;
    $$('path',st.svg).forEach(e=>e.style.strokeDashoffset=1-t);
  };
  const dreh=()=>{const d=ziel-jetzt; if(Math.abs(d)<.0004){jetzt=ziel;dreht=false;male();return} jetzt+=d*.14; male(); requestAnimationFrame(dreh)};
  const takt=()=>{
    const r=haus.getBoundingClientRect(); if(r.bottom<-200)return;
    ziel=klemm((innerHeight*.62-r.top-st.y0)/st.dy);
    if(ruhig.matches){ziel=1;jetzt=1;male();return}
    huegel.style.transform=`translateY(${scrollY*.12}px)`;
    if(jetzt===null)jetzt=0; if(!dreht){dreht=true;requestAnimationFrame(dreh)}
  };
  messen(); takte.push(takt); new ResizeObserver(()=>{messen();if(jetzt!==null)male()}).observe(haus);
}

/* Dachaufbau: Schichten heben sich entlang der Dachnormalen */
const schichten=$('.schichten');
if(schichten){
  const li=$$('.lagen li',schichten), img=$$('.stapel img',schichten), stapel=$('.stapel',schichten);
  const NX=-.03795, NY=-.10014, sitz=[.386,.316,.276,.036,.024,0]; /* Meter über der Innenseite */
  const glatt=t=>t*t*(3-2*t); let an=-1, breite=0; new ResizeObserver(([e])=>{breite=e.contentRect.width;stelle()}).observe(stapel);
  const zeig=i=>{if(i===an)return;an=i;li.forEach((l,j)=>{l.classList.toggle('an',j===i);$('button',l).setAttribute('aria-pressed',j===i)})};
  /* auf: 0 geschlossen, 1 aufgefächert. weit: welche Lage gerade oben liegt. Lagen darüber heben ab. */
  let auf=0, weit=0;
  const stelle=()=>img.forEach((m,i)=>{
    const ab=glatt(klemm((weit-i-.72)/.28)), h=(sitz[i]+(5-i)*.60*auf+ab*.7+weit*.26*auf)*breite;
    m.style.transform=`translate(${h*NX}px,${h*NY}px)`; m.style.zIndex=6-i; m.style.opacity=1-ab;
  });
  const takt=()=>{
    if(ruhig.matches){auf=1;if(an<0)zeig(0);weit=an;stelle();return}
    const r=schichten.getBoundingClientRect(), p=klemm(-r.top/(r.height-innerHeight));
    auf=glatt(klemm((p+.04)/.26)); weit=klemm((p-.24)/.74)*5.9999; zeig(Math.floor(weit)); stelle();
  };
  li.forEach((l,i)=>$('button',l).addEventListener('click',()=>{
    if(ruhig.matches){zeig(i);weit=i;stelle();return}
    const r=schichten.getBoundingClientRect(); scrollTo({top:scrollY+r.top+(r.height-innerHeight)*(.24+.74*(i+.5)/6)});
  }));
  takte.push(takt);
}

/* Vorher und nachher */
$$('.schieber').forEach(s=>$('input',s).addEventListener('input',e=>s.style.setProperty('--x',e.target.value+'%')));

/* Material: die neue Deckung läuft vom First abwärts über das Haus */
const schau=$('.schau');
if(schau){
  const D={
    schiefer:['Schieferdach','Gespaltener Stein, jede Platte ein wenig anders. Schiefer bleibt farbecht und passt sich Kehlen und Rundungen an wie kein anderes Material.','etwa 30 kg','22 Grad','80 bis 100 Jahre'],
    ziegel:['Dach aus roten Flachdachziegeln','Gebrannter Ton mit Falz. Schnell verlegt, einzeln tauschbar und für die meisten Einfamilienhäuser die vernünftigste Wahl.','etwa 45 kg','22 Grad','50 bis 80 Jahre'],
    biber:['Dach aus Biberschwanzziegeln','Kleine, runde Ziegel in doppelter Lage. Ein lebendiges Bild für alte Häuser, dafür schwer. Der Dachstuhl muss es tragen können.','etwa 70 kg','30 Grad','60 bis 80 Jahre'],
    zink:['Stehfalzdach aus Titanzink','Leicht, ruhig, mattgrau. Zink bildet eine eigene Schutzschicht und eignet sich auch für sehr flache Dächer.','etwa 6 kg','3 Grad','50 bis 80 Jahre'],
    kupfer:['Stehfalzdach aus Kupfer','Das langlebigste Metall auf dem Dach. Es lässt sich fast wie Stoff um Ecken falzen und verändert über Jahrzehnte seine Farbe.','etwa 6 kg','3 Grad','80 bis 100 Jahre']};
  let nr=0; const url=k=>`assets/img/mat-${k}.webp`;
  new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();Object.keys(D).forEach(k=>new Image().src=url(k))}},{rootMargin:'600px'}).observe(schau);
  const waehle=async k=>{
    const meins=++nr,[alt,t,g,n,d]=D[k];
    $('#mat-text').textContent=t;$('#mat-gewicht').textContent=g;$('#mat-neigung').textContent=n;$('#mat-dauer').textContent=d;
    const i=new Image(); i.src=url(k); i.alt=`Einfamilienhaus, ${alt}`; i.width=1800;i.height=1200;
    try{await i.decode()}catch{} if(meins!==nr)return;
    schau.append(i);
    const a=i.animate(ruhig.matches?[{opacity:0},{opacity:1}]:[{clipPath:'inset(0 0 100% 0)'},{clipPath:'inset(0 0 0% 0)'}],{duration:ruhig.matches?200:900,easing:'cubic-bezier(.77,0,.175,1)'});
    a.finished.then(()=>{while(schau.firstElementChild!==i)schau.firstElementChild.remove()}).catch(()=>{});
  };
  $$('input[name=mat]').forEach(r=>r.addEventListener('change',()=>{waehle(r.value);r.parentElement.scrollIntoView({block:'nearest',inline:'center'})}));
}

/* Patina */
const patina=$('.patina');
if(patina){
  const bilder=$$('.patina-bild img',patina), r=$('#alter'), aus=$('.jahr',patina), notiz=$('.notiz',patina);
  const S=[['Tag 1: blank','Frisch gefalzt glänzt Kupfer wie eine neue Münze. Das hält nur ein paar Wochen.','#c97a52','#131c20'],
    ['Nach dem ersten Jahr','Regen und Luft legen eine dünne Oxidschicht an. Der Glanz geht, ein warmes Braun kommt.','#84462f','#fff'],
    ['Nach etwa 5 Jahren','Dunkelbraun und fast matt. So sehen die meisten Kupferdächer lange Zeit aus.','#4a281d','#fff'],
    ['Nach etwa 15 Jahren','An flachen, nassen Stellen erscheint das erste Grün. Es folgt dem Lauf des Wassers.','#3f5a4f','#fff'],
    ['Nach 30 Jahren und mehr','Die Patina ist geschlossen. Sie schützt das Metall darunter, ganz ohne Anstrich.','#a3d2c0','#131c20']];
  let vor=-1;
  const male=()=>{const v=r.value/100, s=Math.round(v);
    bilder.forEach((b,i)=>b.style.opacity=i===0?1:klemm(v-i+1));
    if(s===vor)return; vor=s; const [j,n,f,t]=S[s]; aus.textContent=j; notiz.textContent=n; r.setAttribute('aria-valuetext',j);
    patina.style.setProperty('--f',f);patina.style.setProperty('--t',t)};
  r.addEventListener('input',male); male();
}

/* Anfrage in drei Schritten */
const form=$('.formular');
if(form){
  const S=$$('[data-schritt]',form), stand=$('.stand',form), vor=$('[data-weiter]',form), rueck=$('[data-zurueck]',form), fertig=$('.fertig',form); let i=0;
  const wunsch=new URLSearchParams(location.search).get('vorhaben'); if(wunsch){const w=$$('[name=vorhaben]',form).find(e=>e.value===wunsch); if(w)w.checked=true}
  const zeig=(k,fokus)=>{i=k;S.forEach((s,j)=>s.hidden=j!==i);stand.textContent=`Schritt ${i+1} von ${S.length}`;rueck.hidden=!i;vor.textContent=i===S.length-1?'Begehung anfragen':'Weiter';
    if(fokus){$('legend',S[i]).focus({preventScroll:true}); if(form.getBoundingClientRect().top<0)form.scrollIntoView()}};
  const melden=(id,t,feld)=>{$('#f-'+id).textContent=t; if(feld){t?feld.setAttribute('aria-invalid','true'):feld.removeAttribute('aria-invalid')} return !t};
  const pruef=[
    ()=>melden('vorhaben',form.vorhaben.value?'':'Bitte wählen Sie eine Möglichkeit aus.')||($('[name=vorhaben]',form).focus(),false),
    ()=>melden('plz',/^\d{5}$/.test(form.plz.value.trim())?'':'Bitte geben Sie fünf Ziffern ein, zum Beispiel 10115.',form.plz)||(form.plz.focus(),false),
    ()=>{const a=melden('name',form.elements.name.value.trim()?'':'Bitte sagen Sie uns, wie Sie heißen.',form.elements.name);
      const t=form.tel.value.trim(), m=form.mail.value.trim(), mailOk=!m||/^\S+@\S+\.\S+$/.test(m), telOk=!t||t.replace(/\D/g,'').length>=6;
      const f=!t&&!m?'Bitte geben Sie eine Telefonnummer oder E-Mail-Adresse an.':!mailOk?'Die E-Mail-Adresse ist unvollständig. Sie braucht ein @ und eine Endung.':!telOk?'Die Telefonnummer ist zu kurz.':'';
      melden('tel',f); [[form.tel,!t&&!m||!telOk],[form.mail,!t&&!m||!mailOk]].forEach(([e,x])=>x&&f?e.setAttribute('aria-invalid','true'):e.removeAttribute('aria-invalid'));
      if(!a)form.elements.name.focus();else if(f)(!mailOk?form.mail:form.tel).focus(); return a&&!f}];
  form.addEventListener('input',e=>{if(e.target.name==='vorhaben')melden('vorhaben','');if(e.target.hasAttribute('aria-invalid')){e.target.removeAttribute('aria-invalid')}});
  rueck.addEventListener('click',()=>zeig(i-1,true));
  form.addEventListener('submit',e=>{e.preventDefault(); if(!pruef[i]())return; if(i<S.length-1)return zeig(i+1,true);
    S[i].hidden=true;vor.parentElement.hidden=true;stand.textContent='';
    const d=new FormData(form), dl=document.createElement('dl');
    for(const [k,n] of [['vorhaben','Vorhaben'],['alter','Deckung'],['plz','Postleitzahl'],['text','Hinweis'],['name','Name'],['tel','Telefon'],['mail','E-Mail']]){const v=(d.get(k)||'').trim(); if(!v)continue; const a=document.createElement('dt'),b=document.createElement('dd');a.textContent=n;b.textContent=v;dl.append(a,b)}
    fertig.innerHTML='<h3 tabindex="-1">So würde Ihre Anfrage bei uns ankommen.</h3><p>FIRSTWERK ist ein fiktiver Betrieb. Ihre Angaben wurden weder gesendet noch gespeichert.</p>';
    const neu=document.createElement('button');neu.type='button';neu.className='knopf';neu.textContent='Neue Anfrage beginnen';
    neu.onclick=()=>{form.reset();fertig.hidden=true;vor.parentElement.hidden=false;zeig(0,true)};
    fertig.append(dl,neu);fertig.hidden=false;$('h3',fertig).focus({preventScroll:true});form.scrollIntoView({block:'start'});
  });
  zeig(0);
}
lauf();
