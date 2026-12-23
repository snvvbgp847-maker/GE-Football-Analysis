
function advanced(){
 return `<div class="row tight"><h2>Analisi della sessione</h2><button class="noPrint" onclick="window.print()">Stampa / PDF</button></div>
 <section class="sheet"><div class="k">Kloppy · mplsoccer</div><h2>Tag e posizioni</h2><p>Kloppy raggruppa i tag della sessione per squadra. I due filtri si applicano alla mappa.</p>
 <div class="tools noPrint"><select id="geSide" aria-label="Direzione mappa"><option value="-1">Tutte le direzioni</option>${opts(sides,-1)}</select><select id="gePhase" aria-label="Fase mappa"><option value="-1">Tutte le fasi</option>${opts(phases,-1)}</select><button class="strong" onclick="processGE('session',this)">Analizza sessione</button></div><div id="session" aria-live="polite"></div></section>
 <div class="grid"><section class="sheet"><div class="k">StatsBomb Open Data</div><h2>Studia una gara pubblica</h2>
 <p>Carica il JSON eventi di una partita, oppure scaricalo tramite ID. L’esempio 3869685 è la finale del Mondiale 2022.</p>
 <div class="tools noPrint"><label class="btn">Apri JSON locale<input id="sbFile" hidden type="file" accept=".json" onchange="if(this.files.length)processGE('statsbomb',this,true)"></label></div>
 <div class="tools tight noPrint"><input id="sbID" aria-label="ID gara" value="3869685" inputmode="numeric" style="width:118px"><button onclick="processGE('statsbomb',this)">Scarica per ID</button></div>
 <small>Il download interroga GitHub solo per l’ID indicato. Nessun dato della tua gara viene inviato.</small></section>
 <section class="sheet"><div class="k">Penaltyblog · Poisson</div><h2>Stima pre-partita</h2><p>Usa i risultati finali di un unico campionato. Verranno escluse le gare dalla data scelta in poi.</p>
 <div class="noPrint"><input id="resultsFile" type="file" aria-label="Risultati" accept=".csv"><button class="link" onclick="saveFile('Esempio_simulato.csv','\uFEFF'+exampleCSV,'text/csv')">CSV di esempio</button>
 <div class="cols">${field('homeGE','Casa',m.a)}${field('awayGE','Ospite',m.b)}</div>
 ${field('cutoff','Data partita',m.date,'date')}
 <div class="tools"><button class="strong" onclick="processGE('season',this)">Calcola sul CSV</button><button onclick="processGE('season',this,true)">Prova simulata</button></div></div></section></div>
 <div id="season" aria-live="polite"></div><div id="statsbomb" aria-live="polite"></div>`
}
const exampleCSV=__GE_SAMPLE__;
function picture(png,name){
 return png?`<img alt="Mappa delle azioni" style="width:100%;border-radius:8px;display:block;margin:12px auto" src="data:image/png;base64,${png}"><a class="noPrint" download="${name}.png" href="data:image/png;base64,${png}">Salva mappa PNG</a>`:'<p class="notice">Nessun punto disponibile. Le coordinate mancanti non vengono stimate.</p>'
}
function drawTags(r,caption){
 let {tags:t,chart:c}=r;
 return `<hr><div class="grid"><div><h3>${t.total} tag normalizzati · ${t.duplicates} copie escluse</h3><div class="scroll"><table><thead><tr><th>Squadra</th><th>Evento</th><th>N.</th><th>Secondi</th></tr></thead><tbody>${t.rows.map(row=>'<tr>'+row.map(x=>'<td>'+h(x)+'</td>').join('')+'</tr>').join('')}</tbody></table></div><p class="sub">Durate senza sovrapposizioni entro ciascuna riga. I tag di fase non misurano il possesso effettivo.</p></div><div><h3>${h(caption)}</h3>${c.located} su ${c.total} tag con coordinate valide. ${picture(c.png,'GE_eventi')}<p class="sub">Campo 105 × 68 · Origine in alto a sinistra. Le zone più scure indicano più eventi.</p></div></div>`
}
function drawSB(rows,source){
 return `<section class="sheet tight"><div class="k">Riferimento separato · StatsBomb Open Data</div><h2>${h(rows[0].team)} – ${h(rows[1].team)}</h2><p>${h(source)} · Tiri in verde e passaggi completati che entrano nell’ultimo terzo in azzurro. Attacco verso destra.</p>
 <div class="cols">${rows.map((d,i)=>`<div><h3>${h(d.team)}</h3><b>${d.shots} tiri · ${d.xg==null?'xG n/d':d.xg.toFixed(2)+' xG'}</b> (${d.xg_count}/${d.shots} con xG)
 <p>${d.complete}/${d.passes} passaggi completati · ${d.entries_n} ingressi con coordinate</p>${picture(d.png,'StatsBomb_'+(i+1))}</div>`).join('')}</div>
 <p class="sub">Tempi regolamentari ed eventuali supplementari. Serie finale esclusa. xG forniti da StatsBomb. Per pubblicare, cita StatsBomb e aggiungi il logo come previsto dalle condizioni Open Data.</p></section>`
}
function drawSeason(d,sim){
 let [w,t,l,a,b]=d.values;
 return `<section class="sheet tight"><div class="k">${sim?'Esempio con dati simulati':'Storico CSV'} · Poisson</div><h2>${h(d.home)} – ${h(d.away)}</h2><p>${d.n} gare precedenti al ${h(d.cutoff)} · ${d.h} della squadra di casa, ${d.a} dell’ospite. ${d.ignored} escluse per data e ${d.duplicates} copie escluse.</p>
 ${[w,t,l].map((p,i)=>`<div style="display:grid;grid-template-columns:30% auto 60px;align-items:center;gap:12px;margin:12px 0"><b>${h([d.home,'Pareggio',d.away][i])}</b><div class="bar"><i style="width:${p*100}%"></i></div><b>${(p*100).toFixed(1)}%</b></div>`).join('')}
 <p>Gol medi stimati dal modello · ${a.toFixed(2)} – ${b.toFixed(2)}</p><p class="sub">Stime dai risultati storici, distinte dagli xG dei singoli tiri. Il modello non considera assenze, variazioni tattiche o qualità del campione. Nessuna validazione predittiva sul campionato.</p></section>`
}
async function processGE(op,btn,example=false){
 const target=$(op);
 btn.disabled=true;target.innerHTML='<p>Elaborazione in corso…</p>';
 try{
 let payload={op},caption;
 if(op==='session'){
   caption=['geSide','gePhase'].map(id=>$(id).selectedOptions[0].textContent).join(' · ');
   Object.assign(payload,{xml:toXML(m,m.events),events:m.events.map(({p,side,x,y})=>({p,side,x,y})),side:+$('geSide').value,phase:+$('gePhase').value})
 }else if(op==='statsbomb'){
   if(example){
     const f=$('sbFile').files[0];caption=f.name;
     payload.events=JSON.parse(await f.text())
   }else{payload.id=$('sbID').value.trim();caption='ID '+payload.id}
 }else{
   if(example)Object.assign(payload,{csv:exampleCSV,home:'Blu',away:'Rossi',cutoff:'2026-04-01'});
   else{
     const f=$('resultsFile').files[0];if(!f)throw Error('Seleziona un CSV di risultati.');
     Object.assign(payload,{home:$('homeGE').value,away:$('awayGE').value,cutoff:$('cutoff').value,csv:await f.text()})
   }
 }
 const resp=await fetch('/analisi',{method:'POST',headers:{'Content-Type':'application/json','X-GE':'__GE_KEY__'},body:JSON.stringify(payload)});
 const data=await resp.json();if(!resp.ok)throw Error(data.error||'Ricarica la pagina per rinnovare la sessione.');
 target.innerHTML=op==='session'?drawTags(data,caption):op==='statsbomb'?drawSB(data,caption):drawSeason(data,example);
 if(target.isConnected)target.scrollIntoView({block:'nearest'})
 }catch(e){target.textContent=e.name==='SyntaxError'?'File JSON non valido.':e.message}
 finally{btn.disabled=false;if(btn.type==='file')btn.value=''}
}
