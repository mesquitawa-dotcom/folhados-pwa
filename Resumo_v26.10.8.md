# Folhados d’Ouro · Homologação v26.10.8

Base v26.10.7, commit `af4e2b35a9797c888e9d4349dc9b5e4458e77d82`. Cache-fonte anterior `fdo-v26-10-7`, novo `fdo-v26-10-8`. O empacotador atribui um cache próprio ao ambiente publicado. O endereço de testes é https://fdo-homologacao-mesquita.web.app/.

## Produção no ambiente de testes

Menu com botões acessíveis e atalhos por extenso, busca integrada em Fluxo → Agora, atalho de assamento concluído filtrado pela etapa e retorno à origem no histórico de etiquetas. Esses recursos também compõem a candidata de produção v26.11.1.

## Ponto

| Tarefa | Dificuldade observada | Mudança |
| --- | --- | --- |
| Retomar sem internet | O aplicativo esquecia a última marcação já enviada ao ser reaberto sem rede. | O celular vinculado guarda o tipo e o horário da última marcação, usa a fila local e mostra a próxima ação. O funcionário vê a marcação anterior e quantas aguardam envio. |
| Conferir um registro enviado depois | O horário de chegada ao servidor podia substituir o horário real da marcação offline. | Registros com avaliação sem internet usam o horário local do toque. A gerência continua responsável pela aprovação. Uma correção auditada tem precedência. |
| Analisar pendências | Os botões dinâmicos de aprovar, rejeitar, corrigir, concluir solicitação e revogar vínculo podiam perder o identificador no HTML. | Cada botão identifica o funcionário, a marcação ou o aparelho selecionado e mantém as confirmações previstas. |
| Consultar o mês | Um aparelho reaberto offline podia apresentar totais vazios como zero. O mês corrente oferecia uma confirmação ainda indisponível. | Os totais e avisos aguardam conexão nessa situação. A tela informa quando a conferência está disponível e permite solicitar correção. |

O primeiro acesso depois da atualização precisa de conexão para preparar o resumo local da jornada. Uma revogação ou inativação reconhecida online invalida a sessão offline. A fila local de outras identidades é preservada. Os registros e as decisões originais continuam no histórico. A interface da gerência indica a aba selecionada e aceita as abas em mais de uma linha em telas estreitas.

## Verificação e retorno

Alterações em `index.html`, `ponto.html`, `ponto.js`, `sw.js`, `tools/validate_fdo.py`, `tools/test_fluxo_v26_7.py`, `tools/test_ponto_piloto.js` e `tools/smoke_ponto_v26_9.py`. As verificações usam registros fictícios para testar ações da gerência, marcações offline, recarga da página, sincronização, busca, saldos e navegação. Totais das cinco receitas em gramas: 15.464, 15.690, 15.544, 15.564 e 15.714. Receita Teste de referência: 15.448.

Validar em um celular de teste autorizado com GPS real, dentro e fora da área, antes de aprovar o Ponto. A promoção para a fábrica exige aprovação expressa de Wagner. Para reverter, reverter o commit desta entrega na branch homologacao, preservar a fila de marcações e publicar um novo cache.
