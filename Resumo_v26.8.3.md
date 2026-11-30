# Folhados d'Ouro — Resumo v26.8.3

## 1. IDENTIFICAÇÃO
- Entrega: **v26.8.3 — Obs do balde na tela Massa reaproveitada**.
- Repositório: `mesquitawa-dotcom/folhados-pwa`.
- Base anterior: v26.8.2, `main` em `97c8f65225e73f981b4824370ac43ef7500f9398` (conferido em 30/11/2026).
- Cache: `fdo-v26-8-3` (anterior `fdo-v26-8-2`).
- Publicação em produção: **30/11/2026**, via PR **#27** (squash merge), commit **`4405ac7373ae0bc31aaffb313050f57a1e2fb712`** no `main`.
- GitHub Actions: PR #27 e pós-publicação no `main` — **validate, usabilidade e firebase-rules concluídos com sucesso**. GitHub Pages — **build e deploy concluídos com sucesso**.
- URL de produção: `https://mesquitawa-dotcom.github.io/folhados-pwa/`.
- Restauração: v26.8.2 (`97c8f65`), por novo commit e novo identificador de cache.
- Fonte de verdade: código vigente no `main`.

## 2. PRESERVADO
Nenhuma receita, peso, fermento, tempo, regra de produção, histórico, Firebase/Rules, manifest, ícone, vendor ou impressão Bluetooth foi alterado.
Totais das receitas definitivas permanecem: R1 **15.464 g**, R2 **15.690 g**, R3 **15.544 g**, R4 **15.564 g**, R5 **15.714 g**; teste de referência **15.448 g**.
`aprovCalcularR2`, `aprovPerfilDisponivel`, o aviso **MASSA LAMINADA RECONFIGURÁVEL**, os comandos de voz da v26.8.2 e a etiqueta do balde não foram modificados. Sem Obs, a etiqueta das massas sai exatamente como na v26.8.2.

## 3. OBS DO BALDE
Pedido do Wagner em 30/11/2026: registrar, por balde, a composição da massa reaproveitada (ex.: "2500 de pontas e 500 de massa fermentada"), sem fazer parte da receita, para comparar resultados no futuro.
- Tela **Massa reaproveitada**: campo **Obs:** logo abaixo da quantidade (acima de "Sem massa" / "Usar padrão"). Opcional, até 60 caracteres. Exemplo no campo: "Ex.: 2500 de pontas e 500 de massa fermentada".
- Gravação: ao confirmar, vai em `aproveitamentoExecucao.obs` da execução e é copiada para o balde em `etapas.porcionamento_secos.aproveitamento.obs` e `receitaSnapshot.aproveitamentoExecucao.obs`. Espaços extras são removidos. Não altera passos, pesos nem totais.
- Voltar dos lotes das farinhas preserva a Obs; nova escolha de receita começa com o campo vazio. Gerar vários baldes na mesma sessão repete a mesma Obs em todos.
- Histórico do balde: linha **Obs: …** abaixo dos dados do balde (texto protegido contra HTML).
- Etiqueta das massas (4 faixas): com Obs, cada faixa passa a ter 3 linhas — receita/massa reaproveitada, data/temperatura/horas e **Obs: …** (letra reduzida até caber; texto longo é encurtado com "…").

## 4. VOZ NA TELA MASSA REAPROVEITADA
Comandos e falas da v26.8.2 sem mudança.
Novo: ao tocar no campo Obs, o microfone da tela pausa e a linha de estado mostra `🎤 Voz pausada enquanto escreve a Obs.` (texto deduzido; pode ser trocado). Ao sair do campo, o microfone volta. Motivo: impedir que números ditados na Obs (ex.: "2500") mudem a quantidade.
A Obs é escrita pelo teclado; pode ser ditada pelo microfone do próprio teclado do Android. Não há comando de voz do app para a Obs.

## 5. CÓDIGO ALTERADO
- HTML: `label.aprov-obs` com `textarea#aprov-obs` (maxlength 60) na tela `#s-aproveitamento`.
- CSS: `#s-aproveitamento .aprov-obs` (escopado à tela).
- JS: `st.aprovObs`; `aprovObsLer()`, `aprovObsFoco(on)`; `aprovAbrir()` limpa/preserva a Obs; `aprovConfirmar()` grava `obs`; `aprovVoltar()` limpa; `loteObsBalde(lote)`; `desenharEtiquetaMassas()` com layout de 3 linhas quando há Obs; `renderHist()` com linha da Obs.
- Versão em tela e no backup: `Versão 26.8.3 · cache fdo-v26-8-3`, `versao:'26.8.3'`.
- `index.html`: 6.432 linhas.

## 6. VALIDAÇÃO
Executada localmente em 30/11/2026 sobre o código final.
- `node --check` em `sw.js` e no script do `index.html` — OK.
- `tools/validate_fdo.py`: estrutura, cache, totais das receitas e marcadores da v26.8.2 e da Obs — OK.
- 12 suítes Node (v25.1 a v26.8) — OK.
- Chromium: smoke de boot offline, usabilidade v26.6.1 (50), porcionamento v26.6.2 (192), fluxo v26.7 (151), R2 variável v26.8 (22), etiquetas v26.8.1 (18) — OK.
- Novo `tools/test_obs_v26_8_3.py` (32): posição e largura do campo, pausa e retorno do microfone, número na Obs não muda a quantidade, gravação na execução e no balde, totais inalterados, R2 definitiva sem Obs, Voltar preserva, nova escolha limpa, Histórico, etiqueta com Obs nas 4 faixas dentro da largura, etiqueta sem Obs idêntica à anterior, Obs longa encurtada, proteção contra HTML.
- CI do GitHub: validação da estrutura, receitas, retrocompatibilidade, Rules e testes de interface — sucesso; novo teste v26.8.3: **32 verificações aprovadas**.
Não executados: aparelho Android real (teclado/ditado e microfone) e impressora.

## 7. ARQUIVOS ALTERADOS
Código/PWA: `index.html`, `sw.js`.
Validação: `tools/validate_fdo.py` (versão esperada e marcadores da Obs), `tools/test_obs_v26_8_3.py` (novo).
Workflow atualizado: `.github/workflows/validate-fdo.yml`, com execução automatizada do novo teste da Obs.
Este `Resumo_v26.8.3.md` é a documentação da entrega publicada.

## 8. CONTINUIDADE / REVERSÃO
Nos aparelhos: recarregar conectado (ou abrir com `?v=26.8.3`), fechar e abrir novamente e confirmar em Configurações **Versão 26.8.3 · cache fdo-v26-8-3**. Não limpar dados nem desinstalar como primeira medida.
Teste no aparelho: abrir a R2, escrever a Obs, confirmar, concluir o balde e imprimir a etiqueta das massas.
Reversão: novo commit com os arquivos da v26.8.2 (`97c8f65`) e novo identificador de cache, sem force push.

### Registrado para próximas atualizações
- **Massa laminada reconfigurável nas demais receitas (R1, R3, R4, R5)**: adiada por decisão do Wagner em 24/11/2026. Depende da planilha ou da composição de cada receita; nunca reutilizar a fórmula da R2.
- Nomes de receita aparecem cortados na lista em telas estreitas.
- Obs do balde: avaliar se deve aparecer também na etiqueta do balde e nas telas de fluxo (massas, junções); comando de voz próprio para a Obs, se o Wagner quiser.

### Revisão da v26.6/v26.7 contra o plano (24/11/2026)
Conforme o plano: partidas de fatias por produto, formas com composição e sobras, fermentação por formas (registros antigos por balde preservados), frio com temperatura opcional, Rules com `partidas` e `formas`, transação com validação de estado.
Não construído ou diferente do plano:
- Sem comparação **previsto × real** da fermentação; só a duração decorrida.
- Sem **umidade** e sem temperatura na entrada do armário; apenas mínima/máxima opcionais na retirada.
- Sem entidade **Fornada** e sem limite de formas por forno; formas assadas juntas compartilham só o identificador da operação.
- Entrada/saída de armário e assamento **exigem internet**; sem conexão a etapa não é registrada.
- Sem comandos de voz em corte, frio, modelagem, fermentação e assamento; confirmações por caixa de seleção e botão; temperatura do descongelamento em janela `prompt`.
- Rules de `partidas` e `formas` autorizam escrita por aparelho autorizado, sem validação por registro.
- Fora do escopo entregue: tempo e temperatura do forno, qualidade, foto, embalagem, perdas.

### Ponto (piloto v26.9)
- Liberado pelo Wagner para avançar em 24/11/2026. Continua na branch `homologacao`, PR #24 em rascunho; produção não alterada.
- Salário ou valor por hora, tipo, jornada por dia e vigência são campos da tela **Gerência → Funcionários**; a área de GPS fica em **Gerência → Área autorizada**. Nenhum valor financeiro está fixo no código.
- A `homologacao` está na v26.9 com o `main` v26.8.2 mesclado (commit `c3d0c33`). Antes de mesclar o PR #24, trazer também a v26.8.3 para a `homologacao`.
- Faltam, nesta ordem: autorizar o primeiro gerente no Firebase de testes, testar com dados fictícios, publicar as Rules do Ponto no Firebase de produção e só então mesclar o PR #24. Mesclar antes das Rules deixaria o Ponto visível na produção sem funcionar.
