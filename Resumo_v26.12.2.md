# Folhados d’Ouro · Produção e Ponto v26.12.2

## Etiqueta de caixa da Tourage

A etiqueta de caixa da Tourage passa a sair com 40 unidades, e não mais 30. O Wagner corrigiu a caixa em 18/12/2026: no Conta Azul ela é a TOURAGE GM CX C/ 40, código CROIS16 no sistema de vendas (WA-184 e WA-194 do Documento Mestre). Os outros produtos continuam como estavam: M 34, G 30, PF 40, ROLL 60, MINI 100, Pain au Chocolat 24, Pain Suisse 40, Flat Croissants 30 e Danish 40.

A quantidade continua editável na tela antes de imprimir.

## Base e arquivos

A versão anterior de produção é a v26.12.1, commit `468ae1c6fa2b3f2cd45a1734baae1190512932af`. O cache passa de `fdo-v26-12-1` para `fdo-v26-12-2`. Não há migração de dados, e nenhuma receita, peso, fermento, tempo ou regra de produção mudou.

Os arquivos da entrega são `index.html` (valor da Tourage e número da versão), `sw.js`, `tools/validate_fdo.py`, `tools/test_etiquetas_caixas_v2610.js`, `.github/workflows/validate-fdo.yml` e este resumo.

Na verificação automática, o teste das Rules passou a usar Java 25: a versão atual do firebase-tools recusa Java anterior ao 25, e o teste falhava por isso, sem relação com o aplicativo.

## Conferências

O validador do PWA passou, com os mesmos totais de R1 a R5 (15.464 g, 15.690 g, 15.544 g, 15.564 g e 15.714 g) e a Receita Teste de referência com 15.448 g. Também passaram os testes de etiquetas de caixas (agora conferindo Tourage = 40), de outras etiquetas, de estoque, de receitas e da v26.8.

## Atualização e reversão

Publicar é integrar este ramo no `main` (GitHub Pages), e isso só com autorização do Wagner. Para receber no Android, abrir o aplicativo conectado e, se a tela anterior continuar aberta, fechar e reabrir. Para voltar, reverter num novo commit com outra versão de cache.
