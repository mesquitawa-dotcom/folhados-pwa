const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),{randomUUID}=require('crypto');
const html=fs.readFileSync('index.html','utf8');
const code=html.split('// BEGIN ETIQUETAS CAIXAS V2610')[1].split('// END ETIQUETAS CAIXAS V2610')[0];
const store=new Map(),els=new Map(),ctx=vm.createContext({
  Date,crypto:{randomUUID},Uint8Array,
  localStorage:{getItem:k=>store.has(k)?store.get(k):null},
  LS:{s:(k,v)=>store.set(k,JSON.stringify(v))},
  document:{getElementById:k=>{if(!els.has(k))els.set(k,{});return els.get(k)}},
  OP:{atual:()=>({id:'op1'}),pode:()=>true},getOp:()=>'Operador',
  st:{imprimindo:false},uxOcupado:()=>ctx.st.imprimindo,
  btConectarEnviar:async()=>true
});
vm.runInContext(code,ctx);
vm.runInContext("cxPayload=()=>new Uint8Array([1]);abrirHistoricoCaixas=()=>{};renderHistoricoCaixas=()=>{};",ctx);
const run=s=>vm.runInContext(s,ctx);
(async()=>{
  assert.equal(run("cxValidade('2026-12-08')"),'2027-03-08');
  assert.equal(run("cxValidade('2024-02-29')"),'2024-05-29');
  assert.throws(()=>run("cxValidade('2026-02-30')"));
  assert.throws(()=>run("cxValidar('M',0,'2026-12-08',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-12-09',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-01-01',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-12-08',9,'','2026-12-08')"));
  assert.equal(run("CX_ETQ_PRODUTOS.ROLL"),60);
  run("var base=cxValidar('G',10,'2026-12-08',2,'L1','2026-12-08');var a=cxRegistro(base,cxNovoId([]),1,cxOperador());var b=cxRegistro(base,cxNovoId([a]),1,cxOperador());");
  assert.notEqual(run('a.codigo'),run('b.codigo'));
  await run("cxEnviar([a,b],'emissao',true)");
  assert.equal(run('cxLer().length'),2);
  assert.equal(run('cxLer()[0].tentativas[0].status'),'enviado');
  const code=run('cxLer()[0].codigo'),validade=run('cxLer()[0].validade');
  ctx.btConectarEnviar=async()=>undefined;
  await run("cxEnviar([cxLer()[0]],'reimpressao',false)");
  assert.equal(run('cxLer().length'),2);
  assert.equal(run('cxLer()[0].codigo'),code);
  assert.equal(run('cxLer()[0].validade'),validade);
  assert.equal(run('cxLer()[0].tentativas[1].status'),'nao_confirmado');
  assert.equal(run('cxLer()[1].tentativas.length'),1);
  await run("cxEnviar([a],'emissao',true)");
  assert.equal(run('cxLer().length'),2);
  assert.equal(run('cxLer()[0].tentativas.length'),2);
  store.set('fdo_etiquetas_caixas_v2610','{');
  assert.throws(()=>run('cxLer()'));
  assert.equal(store.get('fdo_etiquetas_caixas_v2610'),'{');
  console.log('TESTE ETIQUETAS CAIXAS v26.10 OK');
})().catch(e=>{console.error(e);process.exitCode=1});
