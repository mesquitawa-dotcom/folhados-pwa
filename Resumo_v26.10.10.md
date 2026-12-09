# Folhados d’Ouro · Homologação v26.10.10

Base de homologação v26.10.9, commit `caaa5b2af7fc5f2b15dfbc69dc05e0ca24f0adcf`. O cache-fonte passa de `fdo-v26-10-9` para `fdo-v26-10-10`. O empacotador acrescenta ao cache o identificador da homologação e a assinatura da versão. Endereço para teste no celular: https://fdo-homologacao-mesquita.web.app/?v=26.10.10.

## Tela inicial

Os seis estágios de produção conservam seus nomes, ações e ordem. A área Ferramentas reúne Ver fluxo, Estoque, Etiquetas, Calculadora, Histórico e Configurações em acesso direto. O controle Ponto e a identificação do operador ficam no cabeçalho. Os atalhos seguem as permissões do operador e Configurações mantém a autenticação já existente.

A grade ajusta as colunas à largura disponível e ao tamanho da fonte. A ordem acompanha a sequência de leitura e independe da frequência de uso. Com o menu completo, o espaço vertical livre aumenta a área de toque em retrato. Em telas horizontais largas os dois grupos podem aparecer lado a lado. Os ícones são locais e fazem parte do pré-cache para uso offline.

## Verificação

O teste em Chromium usa um operador fictício, a faixa real de homologação e a tela inicial sem rolagem. Conferiu as doze ações, Ponto e troca de operador em 320 × 568, 360 × 640, 360 × 720, 390 × 844 e 640 × 360. Em 320 × 640 também conferiu fontes-base de 30 e 36 px. Foram verificados os seis destinos das ferramentas em um toque, a tela de senha de Configurações e a filtragem por permissão. A regressão do fluxo totalizou 170 verificações.

Receitas, pesos, fermentos, tempos e produtos conferidos contra a versão-base. Totais R1 a R5 em gramas: 15.464, 15.690, 15.544, 15.564 e 15.714. Receita Teste de referência: 15.448 g.

## Continuidade

Arquivos da entrega: index.html, icones-inicio.png, sw.js, tools/validate_fdo.py, tools/test_fluxo_v26_7.py e este resumo. Testar a leitura e o toque no Android da fábrica usando dados fictícios. O ponto de retorno é o commit-base da v26.10.9. Para reverter, reverter a alteração na homologação e incrementar a versão do cache.
