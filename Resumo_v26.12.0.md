# Folhados d’Ouro · Produção e Ponto v26.12.0

A produção parte da v26.11.1, publicada pelo PR #31 no commit `4a19cd0f1915bafe796dff0b1ddb6fa83ab26e2b`. O Ponto corresponde ao piloto aprovado para publicação, proveniente da homologação `90310ca5bcaff3960aa0dd15e821f008b228dda1` (PR #32). A integração parte de main para preservar a impressão e a navegação da fábrica.

## O que chega ao operador

A busca de lotes, formas e etapas e o retorno ao histórico de etiquetas já fazem parte da v26.11.1. Na v26.12.0, a tela inicial também dá acesso ao Ponto. No celular individual, o funcionário consulta a última marcação e a próxima ação e acompanha o envio das marcações offline. A gerência pode conferir pendências e correções. O Ponto usa um manifesto de instalação próprio.

## Publicação e ativação

- Produção em https://mesquitawa-dotcom.github.io/folhados-pwa/ e Ponto em https://mesquitawa-dotcom.github.io/folhados-pwa/ponto.html.
- O cache da fábrica passa de `fdo-v26-11-1` para `fdo-v26-12-0`. Homologação e produção continuam em domínios e bancos separados.
- O deploy do GitHub Pages entrega as telas. A ativação no Firebase real requer publicar as 16 seções adicionais de regras do Ponto e conferir as regras já ativas da Produção. A versão no repositório, por si só, não confirma a publicação no banco.
- O primeiro vínculo de gerência usa o UID do celular pessoal autorizado. O Android compartilhado da fábrica não deve receber acesso gerencial. Testar o GPS dentro e fora da área antes de usar marcações reais.
- O Ponto é um piloto de controle interno. Os testes automatizados usam dados fictícios.

## Arquivos, conferências e reversão

A integração acrescenta `ponto.html`, `ponto.js`, `ponto-manifest.json` e os três testes do Ponto. Atualiza `index.html`, `sw.js`, `database.rules.json`, `tools/validate_fdo.py` e o workflow de validação. O manifesto da Produção mantém a identidade instalada. Os testes de navegador, regras e receitas fazem parte do CI da versão.

Totais de referência em gramas para R1 a R5, respectivamente, 15.464, 15.690, 15.544, 15.564 e 15.714. Receita Teste de referência, 15.448 g.

O ponto de restauração é `backup/pre-ponto-v26-12-0-2026-12-09`. Para reverter as telas, usar um novo commit de reversão com cache atualizado. Preservar marcações no banco e filas offline dos aparelhos ao reverter.
