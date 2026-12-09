# Folhados d’Ouro · Produção e Ponto v26.12.1

## Tela da fábrica

A v26.12.1 leva à fábrica a tela inicial aprovada na homologação v26.10.10, PR #35. As seis etapas de produção conservam a sequência e os comandos. As ferramentas Ver fluxo, Estoque, Etiquetas, Calculadora, Histórico e Configurações ficam visíveis conforme a permissão do operador. O Ponto e a troca de operador ficam no cabeçalho.

O tamanho e a disposição dos botões acompanham a largura, a altura e o tamanho da letra. A ordem de leitura é fixa. Os ícones das ferramentas ficam disponíveis offline.

## Base e arquivos

A versão anterior de produção é a v26.12.0, commit `70042ef875c7f3bce56816ee545064a4eda22e3d`. O cache passa de `fdo-v26-12-0` para `fdo-v26-12-1`. Os módulos de produção, Ponto, impressão Bluetooth e sincronização seguem na base da fábrica. A publicação da tela usa o GitHub Pages. Não há migração de dados.

Os arquivos da entrega são `index.html`, `icones-inicio.png`, `sw.js`, `tools/validate_fdo.py`, `tools/test_fluxo_v26_7.py` e este resumo.

## Conferências

Com um operador fictício e acesso completo, as doze ações, o Ponto e a troca de operador couberam em 320 × 568, 360 × 640, 360 × 720, 390 × 844 e 640 × 360. Em 320 × 640, também couberam com fonte-base de 30 e 36 px. Os seis atalhos abriram o destino esperado com um toque. A permissão de Histórico controlou a exibição de Histórico e Ver fluxo.

O teste de navegador completou 170 verificações. O validador do PWA e os testes de sincronização, Ponto, estoque, etiquetas e receitas passaram. A comparação com a v26.12.0 confirmou os mesmos pesos, tempos, fermentos e produtos. Os totais de R1 a R5 são, respectivamente, 15.464 g, 15.690 g, 15.544 g, 15.564 g e 15.714 g. A Receita Teste de referência soma 15.448 g.

## Atualização e reversão

Para receber a versão no Android, abrir o aplicativo conectado. Se a tela anterior continuar aberta, fechar e reabrir o aplicativo.

O ponto de restauração é `backup/pre-v26-12-1-2026-12-09`, no commit da v26.12.0. Para voltar ao desenho anterior, reverter a alteração em um novo commit e usar uma nova versão de cache. O procedimento preserva registros e filas offline.
