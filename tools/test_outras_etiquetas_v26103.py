"""Editor de etiquetas avulsas, dados sintéticos, sem rede nem impressora."""
from pathlib import Path
import base64, http.server, json, os, shutil, threading
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FDO_TEST_ARTIFACT_DIR','/tmp/fdo-outras-etiquetas')); OUT.mkdir(parents=True,exist_ok=True)
SEED={'fdo_key':'TESTE_SEM_ACESSO_REAL','fdo_geo_ativo':False,'fdo_device_uid_v25':'teste-aparelho','fdo_device_auth_v25':{'uid':'teste-aparelho','aprovado':True,'nome':'Teste'},'fdo_migr_v248':True,'fdo_pin_ativo':False,'fdo_operadores':[{'id':'teste-op','nome':'Operador de teste','ativo':True,'pin':'8877','perms':{'etiquetas':True}}],'fdo_op_atual':'teste-op'}
class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT),**kw)
    def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Quiet)
threading.Thread(target=server.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{server.server_port}/'
try:
  with sync_playwright() as pw:
    exe=shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
    browser=pw.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    ctx=browser.new_context(viewport={'width':390,'height':844},locale='pt-BR',timezone_id='America/Sao_Paulo',service_workers='block')
    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(URL) else r.abort())
    ctx.add_init_script("Object.defineProperty(Navigator.prototype,'onLine',{get:()=>false,configurable:true});const seed="+json.dumps(SEED)+";Object.entries(seed).forEach(([k,v])=>localStorage.setItem(k,JSON.stringify(v)));")
    p=ctx.new_page();p.set_default_timeout(6000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept())
    p.goto(URL+'index.html',wait_until='domcontentloaded')
    p.wait_for_function("DEVICE.bootLiberado===true && uxTelaAtual()==='start'",timeout=15000)
    p.evaluate("FB.db=null;falar=()=>{};falarForcado=()=>{};iniciarVoz=()=>{};pararVoz=()=>{};pedirWakeLock=()=>{};btConectarEnviar=async()=>true;")
    p.evaluate("abrirMenuEtiquetas();")
    assert p.evaluate("uxTelaAtual()==='etiquetas-menu'")
    p.evaluate("entrarEtiquetasCaixas();cxAjustarQuantidade('num',1)")
    assert p.locator('#cx-etq-num').input_value()=='2'
    p.evaluate("voltarTela();abrirImpressoraEtiquetas();")
    assert p.evaluate("uxTelaAtual()==='etiquetas-impressora'")
    p.evaluate("voltarTela();abrirOutrasEtiquetas();")
    assert p.locator('#out-etq-modelos button').count()==1
    assert p.locator('#out-etq-modelos button').first.inner_text()=='Modo de preparo'
    assert p.locator('#out-etq-img').is_visible()
    assert p.locator('#out-etq-print').is_visible()
    assert not p.locator('#out-etq-nome').is_visible()
    assert not p.locator('#out-etq-texto').is_visible()
    assert not p.locator('#out-etq-editor').is_visible()
    initial=p.evaluate("JSON.stringify(outModelos())")
    original=p.locator('#out-etq-img').get_attribute('src')
    p.locator('#out-etq-gerenciar-btn').click()
    p.locator('#out-etq-editar').click()
    assert p.locator('#out-etq-texto').is_visible()
    assert p.locator('#out-etq-dock').is_visible()
    assert not p.locator('#out-etq-print').is_visible()
    p.locator('#out-etq-texto').fill('Alteração que não será salva')
    p.evaluate("outrasImprimir()")
    assert p.evaluate("outLer(OUT_HIST).length")==0
    p.locator('#out-etq-cancelar').click()
    assert p.evaluate("JSON.stringify(outModelos())")==initial
    assert p.locator('#out-etq-img').get_attribute('src')==original
    assert not p.locator('#out-etq-texto').is_visible()
    p.locator('#out-etq-nova').click()
    p.locator('#out-etq-nome').fill('Teste formato')
    p.locator('#out-etq-texto').fill('Texto teste\n\nEita etiqueta boa')
    assert not p.locator('#out-etq-salvar').is_disabled()
    sizes=p.evaluate("outDesenhar(outTextoAtual(),outFormatoSnapshot()).outLayout.tamanhos")
    assert sizes[0]>35,sizes
    p.set_viewport_size({'width':360,'height':640})
    p.evaluate("outEl('painel-edicao').closest('.pos-scroll').scrollTop=9999")
    assert p.evaluate("outEl('dock').getBoundingClientRect().bottom<=innerHeight && outEl('img').getBoundingClientRect().top>=0")
    before=p.locator('#out-etq-img').get_attribute('src')
    p.locator('#out-etq-dock button[aria-label="Diminuir letras"]').click()
    assert p.locator('#out-etq-img').get_attribute('src')!=before
    p.locator('#out-etq-dock button[data-out-align="center"]').click()
    p.locator('#out-etq-bold').click()
    p.set_viewport_size({'width':390,'height':844})
    assert p.evaluate("outDesenhar(outTextoAtual(),outFormatoSnapshot()).outLayout.tamanhos[0]")<sizes[0]
    assert p.evaluate("outFormato.align==='center' && outFormato.negrito")
    p.locator('#out-etq-salvar').click()
    saved=p.evaluate("outModelos().find(m=>m.nome==='Teste formato')")
    assert saved['formato']['negrito'] and saved['formato']['align']=='center'
    assert saved['texto']=='Texto teste\n\nEita etiqueta boa'
    assert not p.locator('#out-etq-texto').is_visible()
    assert not p.locator('#out-etq-dock').is_visible()
    assert p.locator('#out-etq-print').is_visible()
    p.locator('#out-etq-gerenciar-btn').click()
    p.locator('#out-etq-editar').click()
    assert p.evaluate("outFormato.negrito && outFormato.escala===90")
    p.evaluate("outrasAlternarBlocos();outrasAdicionarBloco();")
    p.locator('#out-etq-blocos textarea').nth(0).fill('ATENÇÃO')
    p.locator('#out-etq-blocos textarea').nth(1).fill('Manter congelado a -18°C')
    assert p.locator('#out-etq-dock').is_visible()
    assert not p.locator('#out-etq-toolbar').is_visible()
    p.evaluate("outFormato.blocos[0].tamanho=85;outFormato.blocos[0].negrito=true;outFormato.blocos[0].align='center';outrasVertical('spread');outrasSalvarModelo();")
    lay=p.evaluate("outDesenhar(outTextoAtual(),outFormatoSnapshot()).outLayout")
    assert len(lay['tamanhos'])==2 and lay['tamanhos'][0]>lay['tamanhos'][1],lay
    assert all(16<=l['x']<=464 and 16<=l['y']<=384 for l in lay['linhas']),lay
    data=p.locator('#out-etq-img').get_attribute('src');(OUT/'etiqueta-blocos.png').write_bytes(base64.b64decode(data.split(',',1)[1]))
    # Hidden draft fields cannot affect a print.
    p.evaluate("outEl('texto').value='NÃO IMPRIMIR';outEl('nome').value='NÃO USAR';outFormato.blocos[0].texto='NÃO IMPRIMIR';outrasPrevia();")
    assert p.locator('#out-etq-img').get_attribute('src')==data
    p.evaluate("outrasImprimir()")
    record=p.evaluate("outLer(OUT_HIST).slice(-1)[0]")
    assert record['status']=='enviado' and record['formato']['modo']=='blocos',record
    assert record['nome']=='Teste formato' and record['formato']['blocos'][0]['texto']=='ATENÇÃO'
    p.evaluate("outrasSelecionar('modo-preparo');document.querySelector('#out-etq-hist button').click();")
    assert p.evaluate("!outEmEdicao && outSelecionado.historico && outFormatoSnapshot().blocos[0].texto==='ATENÇÃO'")
    assert p.locator('#out-etq-img').get_attribute('src')==data
    assert p.locator('#out-etq-editar').is_disabled()
    p.evaluate("outrasSelecionar('modo-preparo');")
    assert not p.locator('#out-etq-print').is_disabled()
    p.evaluate("LS.s(OUT_MODELOS,[{id:'antigo',nome:'Antigo',texto:'Texto preservado'}]);outAtualizarModelos();outrasSelecionar('antigo');")
    assert p.evaluate("outTextoAtual()")=='Texto preservado'
    assert p.evaluate("outLer(OUT_MODELOS)[0].formato===undefined")
    p.locator('#out-etq-nova').click()
    assert p.evaluate("outEmEdicao && outFormato.modo==='simples' && !outEl('simples').hidden && outEl('blocos-area').hidden")
    p.locator('#out-etq-texto').fill('Texto curto')
    assert not p.locator('#out-etq-salvar').is_disabled()
    p.locator('#out-etq-texto').evaluate("(el,t)=>{el.value=t;el.dispatchEvent(new Event('input',{bubbles:true}));}", 'A\n'*400)
    assert p.locator('#out-etq-salvar').is_disabled()
    assert 'Texto muito longo' in p.locator('#out-etq-status').inner_text()
    p.locator('#out-etq-texto').fill('Texto recuperado')
    assert not p.locator('#out-etq-salvar').is_disabled()
    p.evaluate("voltarTela()")
    assert p.evaluate("!outEmEdicao && uxTelaAtual()==='etiquetas-outras' && outTextoAtual()==='Texto preservado'")
    assert not p.locator('#out-etq-texto').is_visible()
    p.locator('#out-etq-gerenciar-btn').click()
    p.evaluate("outrasDuplicarModelo()")
    assert p.evaluate("outEmEdicao && outAtual===''")
    assert 'cópia' in p.locator('#out-etq-nome').input_value()
    p.locator('#out-etq-salvar').click()
    assert p.evaluate("outModelos().length")==3
    p.locator('#out-etq-gerenciar-btn').click()
    p.evaluate("outrasMoverModelo(-1)")
    assert p.evaluate("outModelos()[1].id===outAtual")
    p.evaluate("outrasExcluirModelo()")
    assert p.evaluate("outModelos().length")==2
    assert p.evaluate("outLer(OUT_HIST).length")==1
    p.evaluate("outrasSelecionar('modo-preparo');outrasGerenciar();outrasExcluirModelo()")
    assert p.evaluate("!outModelos().some(m=>m.id==='modo-preparo')")
    p.evaluate("outrasGerenciar();outrasExcluirModelo()")
    assert p.evaluate("outModelos().length")==0
    assert p.locator('#out-etq-print').is_disabled()
    p.locator('#out-etq-nova').click()
    p.locator('#out-etq-nome').fill('Recuperado')
    p.locator('#out-etq-texto').fill('Texto recuperado')
    p.locator('#out-etq-salvar').click()
    p.evaluate("ampliarPreviaEtiqueta('out-etq-img')")
    assert p.locator('#etq-ampliar').is_visible()
    p.evaluate("fecharPreviaEtiqueta()")
    assert not p.locator('#etq-ampliar').is_visible()
    assert not errors,errors
    browser.close()
    print('EDITOR OUTRAS ETIQUETAS v26.10.7 OK')
finally:
  server.shutdown()
