const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),{randomUUID}=require('crypto');
const html=fs.readFileSync('index.html','utf8');
const code=html.split('// BEGIN ETIQUETAS CAIXAS V2610')[1].split('// END ETIQUETAS CAIXAS V2610')[0];
const store=new Map(),els=new Map(),ctx=vm.createContext({
  Date,crypto:{randomUUID},Uint8Array,TextEncoder,
  localStorage:{getItem:k=>store.has(k)?store.get(k):null},
  LS:{g:(k,d)=>store.has(k)?JSON.parse(store.get(k)):d,s:(k,v)=>store.set(k,JSON.stringify(v))},
  document:{getElementById:k=>{if(!els.has(k))els.set(k,{});return els.get(k)}},
  OP:{atual:()=>({id:'op1'}),pode:()=>true},getOp:()=>'Operador',
  st:{imprimindo:false},uxOcupado:()=>ctx.st.imprimindo,
  btConectarEnviar:async()=>true
});
vm.runInContext(code,ctx);
vm.runInContext(html.split('// BEGIN OUTRAS ETIQUETAS V26102')[1].split('// END OUTRAS ETIQUETAS V26102')[0],ctx);
vm.runInContext("cxPayload=()=>new Uint8Array([1]);abrirHistoricoCaixas=()=>{};renderHistoricoCaixas=()=>{};",ctx);
const run=s=>vm.runInContext(s,ctx);
(async()=>{
  assert.equal(run("cxRitmo(1)"),20);
  assert.equal(run("cxRitmo(3)"),10);
  store.set('fdo_etq_caixas_ritmo',JSON.stringify('normal'));
  assert.equal(run("cxRitmo(3)"),20);
  store.delete('fdo_etq_caixas_ritmo');
  const esc=[27,64,27,97,1];
  ctx.parts=[new Uint8Array([...esc,10,11]),new Uint8Array([...esc,20,21])];
  assert.deepEqual(Array.from(run("cxJuntarPayloads(parts,'escpos',true)")),[...esc,10,11,20,21]);
  assert.deepEqual(Array.from(run("cxJuntarPayloads(parts,'escpos',false)")),[...esc,10,11,...esc,20,21]);
  const prefix=Array.from(new TextEncoder().encode('SIZE 60 mm,50 mm\r\nGAP 2 mm,0 mm\r\nDIRECTION 1\r\nREFERENCE 0,0\r\n'));
  ctx.parts=[new Uint8Array([...prefix,65,1]),new Uint8Array([...prefix,66,2])];
  assert.deepEqual(Array.from(run("cxJuntarPayloads(parts,'tspl',true)")),[...prefix,65,1,66,2]);
  assert.deepEqual(Array.from(run("cxJuntarPayloads(parts,'cpcl',true)")),[...prefix,65,1,...prefix,66,2]);
  assert.equal(run("cxValidade('2026-12-08')"),'2027-03-08');
  assert.equal(run("cxValidade('2024-02-29')"),'2024-05-29');
  assert.throws(()=>run("cxValidade('2026-02-30')"));
  assert.throws(()=>run("cxValidar('M',0,'2026-12-08',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-12-09',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-01-01',1,'','2026-12-08')"));
  assert.throws(()=>run("cxValidar('M',34,'2026-12-08',9,'','2026-12-08')"));
  assert.equal(run("CX_ETQ_PRODUTOS.ROLL"),60);
  assert.equal(run("CX_ETQ_PRODUTOS['PAIN AU CHOCOLAT']"),24);
  assert.equal(run("CX_ETQ_PRODUTOS['PAIN SUISSE']"),40);
  assert.equal(run("CX_ETQ_PRODUTOS['FLAT CROISSANTS']"),30);
  assert.equal(run("CX_ETQ_PRODUTOS.DANISH"),40);
  assert.equal(run("CX_ETQ_PRODUTOS.TOURAGE"),40);
  assert.equal(run("Object.hasOwn(CX_ETQ_PRODUTOS,'PAIN')"),false);
  assert.equal(run("outPadrao().auto"),true);
  assert.equal(run("outNormalizar({margem:99}).margem"),16);
  assert.equal(run("outNormalizar({modo:'blocos',blocos:[{texto:'A',tamanho:900,negrito:true}]}).blocos[0].tamanho"),160);
  assert.equal(run("outNormalizar({modo:'blocos',blocos:[]}).blocos.length"),1);
  assert.equal(run("outModelos()[0].nome"),'Modo de preparo');
  assert.ok(run("outModelos()[0].texto.includes('Air Frayer cerca de 4 minutos.')"));
  assert.throws(()=>run("outValidar('',1)"));
  assert.throws(()=>run("outValidar('ok',31)"));
  assert.equal(run("outValidar('oi',3).copias"),3);
  const native=Buffer.from(run("cxNativePayload([{produto:'PAIN AU CHOCOLAT',validade:'2027-03-08',quantidade:24,codigo:'ABC'},{produto:'DANISH',validade:'2027-03-08',quantidade:40,codigo:'DEF'}])")).toString('latin1');
  assert.equal((native.match(/PRINT 1,1/g)||[]).length,2);
  assert.ok(native.includes('Caixa: ABC')&&native.includes('Caixa: DEF')&&native.includes('4°C'));
  assert.ok(native.length<2000);
  const outras=Buffer.from(run("outNativePayload(OUT_PREPARO.texto,6)")).toString('latin1');
  assert.ok(outras.includes('PRINT 1,6'));
  assert.ok(outras.includes('CODEPAGE 1252'));
  assert.throws(()=>run("outNativePayload('texto com 😀',1)"));
  assert.throws(()=>run('outNativePayload(\'texto com "aspas"\',1)'));
  run("var base=cxValidar('G',10,'2026-12-08',2,'L1','2026-12-08');var a=cxRegistro(base,cxNovoId([]),1,cxOperador());var b=cxRegistro(base,cxNovoId([a]),1,cxOperador());");
  assert.notEqual(run('a.codigo'),run('b.codigo'));
  let args;ctx.btConectarEnviar=async(...a)=>{args=a;return true;};
  await run("cxEnviar([a,b],'emissao',true)");
  assert.equal(args[2],true);assert.equal(args[3],10);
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
  console.log('TESTE ETIQUETAS CAIXAS E OUTRAS v26.11.0 OK');
})().catch(e=>{console.error(e);process.exitCode=1});
