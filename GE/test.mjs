// Run from the repository root with node --test GE/test.mjs (Node 20+).
import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
const html=readFileSync(new URL('./GE_Football_Analysis.html',import.meta.url),'utf8')
const script=html.split('<script>')[1].split('</script>')[0]
const core=script.slice(0,script.indexOf('const $=id=>'))
const {classify,fromNodes,duration,stats,toCSV,toXML}=runInNewContext(core+';({classify,fromNodes,duration,stats,toCSV,toXML})')
const fake=(code,start=0,end=2)=>({getElementsByTagName(k){
 if(!['code','start','end'].includes(k))return []
 return [{textContent:String({code,start,end}[k])}]
}})
test('public template contains no seed data',()=>assert.match(html,/const initial=\[\];/))
test('Italian tags and explicit directions',()=>{
 for (const [k,v,side] of [['Gol subito','Gol',1],['Angolo a favore','Angolo',0],['Rigore contro','Rigore',1],['Tiro','Tiro',2],['Punizione a favore','Punizione',0]]){
  const c=classify(k)
  assert.equal(c.type,v);assert.equal(c.side,side)
 }
 assert.equal(classify('Non possesso').p,1)
 assert.equal(classify('Angolo contro','Blu','Blu','Rossi').side,1)
})
test('overlaps, rejected times, duplicate rows and ambiguity',()=>{
 let r=fromNodes([fake('Rigore'),fake('Rigore'),fake('Fase di attacco',1,5),fake('Goal',10,1)],'A','B')
 assert.equal(r.bad,1);assert.equal(r.dupes,1);assert.equal(r.events.length,2)
 assert.equal(duration(r.events),5);assert.equal(stats(r.events)[2][3],1)
})
test('escape XML, protect Excel cells and translate categories',()=>{
 const m={a:'Blu & Bianchi',b:'Rossi',title:'=7',date:''}
 const {events}=fromNodes([fake('Angolo a favore')],m.a,m.b)
 const xml=toXML(m,events)
 assert.ok(xml.includes('<code>Corner</code>'))
 assert.ok(xml.includes('Blu &amp; Bianchi'))
 assert.ok(toCSV(m,events).includes("'=7"))
})
