# Folhados d’Ouro · Produção v26.11.1

Candidata para a fábrica. Base de produção v26.11.0, commit `ac527b5647140017d1edc6369bdcfb15d2ebba97`. A aprovação no celular e o merge em main determinam a entrada em produção. A versão de homologação correspondente é a v26.10.8, que também inclui o piloto do Ponto.

## Revisão pelo olhar do operador

| Tarefa | Dificuldade observada | Mudança |
| --- | --- | --- |
| Achar um balde ou lote | A busca só aparecia depois de escolher um tipo de registro. | Em Fluxo → Agora, uma busca percorre baldes, massas laminadas, fatias e formas. Aceita palavras sem acento e encontra vínculos de origem. Apagar a busca recupera o painel. |
| Conferir o que já saiu do forno | A fila de assamento concluído abria a relação de todas as formas. | O painel abre as formas da etapa selecionada. É possível voltar à lista completa. |
| Abrir uma tarefa | Os cartões principais só respondiam a toque ou clique. Os atalhos do rodapé eram abreviados. | Módulos, histórico e central de etiquetas têm botões nativos e foco visível. Calculadora, Histórico e Configurações aparecem por extenso. O navegador pode ampliar a tela. |
| Reimprimir e voltar | Voltar no histórico de caixas sempre enviava à central de etiquetas. | O retorno respeita a tela de origem, inclusive quando a consulta começou na emissão de caixas. |

Prioridade dada à localização de trabalho e à retomada de tarefas. Os saldos do fluxo reutilizam os dados carregados durante a consulta. Receitas, comandos de voz, gravação das etapas, vínculos e permissões operacionais seguem as regras da versão-base.

## Arquivos e verificação

Aplicação em `index.html`, cache em `sw.js`, validação em `tools/validate_fdo.py` e cenários de navegador em `tools/test_fluxo_v26_7.py`. O cache passa de `fdo-v26-11-0` para `fdo-v26-11-1`. O manifesto conserva a identidade de instalação.

Referência de totais em gramas, na ordem R1 a R5: 15.464, 15.690, 15.544, 15.564 e 15.714. Receita Teste de referência: 15.448. O comparativo automatizado também cobre a configuração das receitas, fermentos e produtos.

## Aprovação e reversão

Na homologação, procurar um balde pelo número e seguir do balde até uma forma. No histórico de etiquetas, abrir o histórico de caixas e tocar em Voltar. A aprovação de Produção pode ser feita independentemente da do Ponto. Para reverter depois de uma promoção, reverter o commit da promoção no GitHub e publicar com uma nova versão de cache, preservando dados locais e históricos.
