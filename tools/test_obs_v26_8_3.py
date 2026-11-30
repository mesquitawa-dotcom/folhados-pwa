"""Obs do balde v26.8.3: campo na tela Massa reaproveitada, registro no balde,
Histórico e linha própria na etiqueta das massas. Receita e pesos não mudam.
Dados sintéticos locais; sem acesso a Firebase/produção.
"""
from pathlib import Path
import base64, http.server, json, os, shutil, threading
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FDO_TEST_ARTIFACT_DIR','/tmp/fdo-obs-v26-8-3'))
OUT.mkdir(parents=True,exist_ok=True)
SEED={
 'fdo_key':'TESTE_SEM_ACESSO_REAL','fdo_geo_ativo':False,
 'fdo_device_uid_v25':'teste-aparelho',
 'fdo_device_auth_v25':{'uid':'teste-aparelho','aprovado':True,'nome':'Teste'},
 'fdo_migr_v248':True,'fdo_pin_ativo':False,
 'fdo_farinha_lotes_atuais':{'bagatelle':'TESTE-BAG','italiana00':'TESTE-00'},
 'fdo_operadores':[{'id':'teste-op','nome':'Operador de teste','ativo':True,'pin':'8877',
   'perms':{k:True for k in ['porcionamento','historico','calculadora']}}],
 'fdo_op_atual':'teste-op'
}
OBS='2500 de pontas e 500 de massa fermentada'
# Microfone simulado: conta quantas vezes a tela liga e desliga o reconhecimento.
INIT=("Object.defineProperty(Navigator.prototype,'onLine',{get:()=>false,configurable:true});"
      "window.__sr={start:0,stop:0,ativos:0};"
      "class FakeSR{start(){__sr.start++;__sr.ativos++;}stop(){__sr.stop++;__sr.ativos=Math.max(0,__sr.ativos-1);}}"
      "window.SpeechRecognition=FakeSR;window.webkitSpeechRecognition=FakeSR;")
checks=[];errors=[]

def check(nome,valor,detail=None):
    if not valor: raise AssertionError(nome+(': '+repr(detail) if detail is not None else ''))
    checks.append(nome);print('OK',nome,flush=True)

def save_data_url(data_url,name):
    (OUT/name).write_bytes(base64.b64decode(data_url.split(',',1)[1]))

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
    ctx=browser.new_context(viewport={'width':360,'height':740},locale='pt-BR',timezone_id='America/Sao_Paulo',service_workers='block')
    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(URL) else r.abort())
    ctx.add_init_script(INIT+'const seed='+json.dumps(SEED)+';Object.entries(seed).forEach(([k,v])=>localStorage.setItem(k,JSON.stringify(v)));')
    p=ctx.new_page();p.set_default_timeout(5000);p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda d:d.accept('') if d.type=='prompt' else d.accept())
    p.goto(URL+'index.html',wait_until='domcontentloaded')
    p.wait_for_function("DEVICE.bootLiberado===true && uxTelaAtual()==='start'",timeout=15000)
    p.evaluate("FB.db=null;falar=()=>{};falarForcado=()=>{};iniciarVoz=()=>{};pararVoz=()=>{};pedirWakeLock=()=>{};")
    # R2 definitiva vigente no aparelho (mesma do teste v26.8), que libera a tela Massa reaproveitada.
    p.evaluate("""()=>{
      const r=montarReceita(
        {nome:'Receita 2 - MASSA 3 KG',rotulo:'R2',farinhas:'Bagatelle 3500 g, Italiana 4280 g (sem Feuilletage)'},
        3500,0,4280,{agua:3580,acucar:878,leite:174,sal:174,manteiga:0,aprov:3000,fermento:84}
      );
      r.batimento=clonarReceita(RECEITAS.r2.batimento);
      LS.s('fdo_receitas_definitivas',[{id:'r2',numero:2,ativo:true,origem:'receita_padrao',receita:r,criadoTs:1,atualizadoTs:1}]);
      aplicarReceitasDefinitivas();
      window.fetch=async()=>{const d=new Date();d.setDate(d.getDate()+1);const day=d.toISOString().split('T')[0];
        return {ok:true,json:async()=>({hourly:{time:Array.from({length:7},(_,i)=>day+'T0'+i+':00'),temperature_2m:Array(7).fill(20)}})}};
    }""")
    total_r2=p.evaluate("(RECEITAS.r2.passos||[]).reduce((a,x)=>a+(Number(x.g)||0),0)")
    padrao_r2=p.evaluate("(montarReceita({nome:'R2',rotulo:'R2',farinhas:''},3500,0,4270,{agua:3500,acucar:876,aprov:3000}).passos||[]).reduce((a,x)=>a+(Number(x.g)||0),0)")
    check('R2 padrão do código continua 15.690 g',padrao_r2==15690,padrao_r2)

    p.locator('#s-start [data-perm="porcionamento"]').click()
    p.locator('#s-porc-menu [onclick="ir(\'receitas\')"]').click()
    p.locator('#receitas-list [onclick="iniciarReceita(\'r2\')"]').click()
    check('R2 abre a tela Massa reaproveitada',p.evaluate("uxTelaAtual()==='aproveitamento'"))
    obs=p.locator('#aprov-obs')
    check('Campo Obs visível e vazio',obs.is_visible() and obs.input_value()=='')
    check('Rótulo exato "Obs:"',p.locator('#s-aproveitamento .aprov-obs span').inner_text().strip()=='Obs:')
    bq=p.locator('#s-aproveitamento .aprov-input-row').bounding_box();bo=obs.bounding_box();bb=p.locator('#s-aproveitamento .aprov-quick').bounding_box()
    check('Obs fica logo abaixo da quantidade e acima dos atalhos',bq['y']+bq['height']<=bo['y'] and bo['y']+bo['height']<=bb['y'],(bq,bo,bb))
    vw=p.evaluate("innerWidth")
    check('Obs cabe na largura da tela',bo['x']>=0 and bo['x']+bo['width']<=vw,(bo,vw))
    check('Obs limitada a 60 caracteres',obs.get_attribute('maxlength')=='60')
    check('Microfone da tela ligado ao abrir',p.evaluate("!!st.aprovRec&&__sr.ativos===1"))

    obs.click()
    check('Ao escrever a Obs o microfone pausa',p.evaluate("!st.aprovRec&&__sr.ativos===0"))
    check('Linha de voz avisa a pausa','pausada' in p.locator('#aprov-voz').inner_text())
    obs.fill(OBS)
    check('Número escrito na Obs não muda a quantidade',p.locator('#aprov-qtd').input_value()=='3000')
    p.locator('#aprov-qtd').click();p.wait_for_timeout(450)
    check('Ao sair da Obs o microfone volta',p.evaluate("!!st.aprovRec&&__sr.ativos===1"))

    p.locator('#aprov-continuar').click()
    check('Confirmação segue para lotes das farinhas',p.evaluate("uxTelaAtual()==='farinha-lotes'"))
    check('Microfone desligado fora da tela',p.evaluate("!st.aprovRec&&__sr.ativos===0"))
    ex=p.evaluate("({obs:st.receitaExecucao.aproveitamentoExecucao.obs,total:(st.receitaExecucao.passos||[]).reduce((a,x)=>a+(Number(x.g)||0),0),def:(RECEITAS.r2.passos||[]).reduce((a,x)=>a+(Number(x.g)||0),0),temObsDef:JSON.stringify(RECEITAS.r2).includes('pontas')})")
    check('Execução guarda a Obs',ex['obs']==OBS,ex)
    check('Total da execução igual ao da R2 vigente (3.000 g)',ex['total']==total_r2,(ex,total_r2))
    check('Receita definitiva intacta e sem Obs',ex['def']==total_r2 and not ex['temObsDef'],ex)

    p.locator('#s-farinha-lotes [data-ux-voltar]').click()
    check('Voltar dos lotes preserva a Obs',p.evaluate("uxTelaAtual()==='aproveitamento'") and p.locator('#aprov-obs').input_value()==OBS)
    p.locator('#s-aproveitamento [data-ux-voltar]').click()
    p.locator('#receitas-list [onclick="iniciarReceita(\'r2\')"]').click()
    check('Nova escolha da receita começa com Obs vazia',p.locator('#aprov-obs').input_value()=='')

    p.locator('#aprov-obs').fill('  '+OBS+'  ')
    p.locator('#aprov-continuar').click()
    p.locator('#far-lotes-confirm-btn').click();p.wait_for_function("uxTelaAtual()==='pre-temp'")
    p.locator('#pre-temp-continuar').click();p.wait_for_function("uxTelaAtual()==='temp'")
    idx=p.evaluate("OPCOES_FERMENTO.findIndex(o=>Number(o.horas)===14)")
    p.evaluate('(i)=>setTempOpcao(i)',idx)
    p.wait_for_function("uxTelaAtual()==='active'")
    for _ in range(20):
      if p.evaluate("st.modo==='pos_secos'"):break
      p.locator('#nav-normal .next').click()
    p.locator('#secos-finalizar-btn').click()
    p.wait_for_function("uxTelaAtual()==='done'&&!st.criandoLote")
    lote=p.evaluate("LS.g('fdo_lotes',[])[0]")
    ps=lote['etapas']['porcionamento_secos']
    check('Balde registra a Obs sem espaços sobrando',ps['aproveitamento'].get('obs')==OBS,ps['aproveitamento'])
    check('Snapshot do balde registra a Obs',lote['receitaSnapshot']['aproveitamentoExecucao'].get('obs')==OBS)
    check('Total do balde igual ao da R2 vigente',ps['total_g']==total_r2,(ps['total_g'],total_r2))

    p.evaluate("ir('history');renderHist()")
    check('Histórico do balde mostra a Obs',('Obs: '+OBS) in p.locator('#hist-list').inner_text())

    res=p.evaluate("""(id)=>{
      const lote=LS.g('fdo_lotes',[]).find(l=>l.id===id);
      const proto=CanvasRenderingContext2D.prototype,orig=proto.fillText,calls=[];
      proto.fillText=function(t,x,y,...r){calls.push({text:String(t),x,y,font:this.font,w:this.measureText(String(t)).width});return orig.call(this,t,x,y,...r);};
      const com=desenharEtiquetaMassas(lote),comCalls=calls.splice(0);
      const sem=JSON.parse(JSON.stringify(lote));delete sem.etapas.porcionamento_secos.aproveitamento.obs;delete sem.receitaSnapshot.aproveitamentoExecucao.obs;
      const semC=desenharEtiquetaMassas(sem),semCalls=calls.splice(0);
      const longa=JSON.parse(JSON.stringify(lote));longa.etapas.porcionamento_secos.aproveitamento.obs='WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW';
      const longaC=desenharEtiquetaMassas(longa),longaCalls=calls.splice(0);
      const xss=JSON.parse(JSON.stringify(lote));xss.etapas.porcionamento_secos.aproveitamento.obs='<img src=x onerror=alert(1)>';
      LS.s('fdo_lotes',[xss].concat(LS.g('fdo_lotes',[])));renderHist();const temImg=!!document.querySelector('#hist-list img');
      LS.s('fdo_lotes',LS.g('fdo_lotes',[]).slice(1));renderHist();
      proto.fillText=orig;
      return {comCalls,semCalls,longaCalls,temImg,com:com.toDataURL('image/png'),sem:semC.toDataURL('image/png'),longa:longaC.toDataURL('image/png')};
    }""",lote['id'])
    linhas=[c for c in res['comCalls'] if c['text']==('Obs: '+OBS)]
    check('Etiqueta das massas tem a linha da Obs nas quatro faixas',len(linhas)==4,linhas)
    check('Linha da Obs fica dentro de cada faixa',all(c['y']%100==90 for c in linhas),linhas)
    check('Linha da Obs cabe na largura da etiqueta',all(c['w']<=456 for c in linhas),linhas)
    check('Com Obs, receita e massa reaproveitada continuam nas quatro faixas',
      sum(c['text']=='Receita 2' for c in res['comCalls'])==4 and sum(c['text']=='3.000 g' for c in res['comCalls'])==4)
    check('Com Obs, data e 14 horas continuam nas quatro faixas',sum('14 horas' in c['text'] for c in res['comCalls'])==4)
    check('Sem Obs a etiqueta mantém o layout anterior',
      not any(c['text'].startswith('Obs:') for c in res['semCalls']) and sorted({c['y']%100 for c in res['semCalls']})==[50,88],res['semCalls'][:4])
    lg=[c for c in res['longaCalls'] if c['text'].startswith('Obs:')]
    check('Obs larga é encurtada sem sair da etiqueta',len(lg)==4 and all(c['w']<=456 and c['text'].endswith('…') for c in lg),lg)
    check('Obs no Histórico é exibida como texto, nunca como HTML',not res['temImg'])
    check('Nenhum erro JavaScript não tratado',not errors,errors)

    save_data_url(res['com'],'etiqueta-massas-com-obs.png')
    save_data_url(res['sem'],'etiqueta-massas-sem-obs.png')
    save_data_url(res['longa'],'etiqueta-massas-obs-longa.png')
    p.evaluate("aplicarReceitasDefinitivas();iniciarReceita('r2')")
    p.locator('#aprov-obs').fill(OBS)
    p.screenshot(path=str(OUT/'tela-massa-reaproveitada-obs.png'),full_page=False)
    browser.close()
    (OUT/'resultado.json').write_text(json.dumps({'ok':True,'checks':checks},ensure_ascii=False,indent=2))
    print('OBS DO BALDE v26.8.3 OK:',len(checks),'verificações')
finally:
  server.shutdown()
