# Homologação v26.10.9 · Tela inicial de produção

Base da homologação v26.10.8, commit `90310ca5bcaff3960aa0dd15e821f008b228dda1`. Cache-fonte atualizado para `fdo-v26-10-9`. O Firebase de testes gera um cache próprio para cada publicação.

A tela inicial reúne as seis etapas em duas colunas na ordem de trabalho. O nome do operador abre a troca, e Ponto tem acesso direto no cabeçalho. Ver fluxo, Estoque e Etiquetas estão abaixo da grade. Mais opções abre Calculadora, Histórico e Configurações. As permissões do operador continuam controlando os atalhos.

A regressão em navegador usa a faixa da homologação e um operador fictício autorizado. Com fonte de 22 px, o último botão termina no pixel 374 nas telas de 320 × 568, 360 × 640 e 390 × 844. Em 320 × 640 com fonte de 30 px, termina no pixel 466. O teste cobre visibilidade e toque nas seis etapas. Conferir no celular real com as configurações de fonte e zoom da fábrica.

As cinco receitas e a receita de teste passaram na comparação. Arquivos da alteração: index.html, sw.js, tools/validate_fdo.py, tools/test_fluxo_v26_7.py e este resumo. Para voltar, reverter a alteração na homologação e incrementar o cache. Testar com dados fictícios em https://fdo-homologacao-mesquita.web.app/.
