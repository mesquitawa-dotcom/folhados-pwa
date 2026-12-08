# Resumo v26.11.0 — promoção isolada de Etiquetas

Data: 08/12/2026. Candidato de produção preparado a partir de main v26.8.3 (b9bc7ae3f198821e7b3bbafd28712a79cdf2ea29). A publicação depende da aprovação das verificações e merge do PR de promoção.

- Produção: https://mesquitawa-dotcom.github.io/folhados-pwa/; cache candidato fdo-v26-11-0.
- Homologação: branch homologacao, v26.10.7 (af4e2b35a9797c888e9d4349dc9b5e4458e77d82), Ponto piloto e Etiquetas, Firebase separado. PR #24 não deve ser mesclado por esta entrega.
- Backup de código anterior: backup/pre-v26-11-0-2026-12-08 (b9bc7ae3f198821e7b3bbafd28712a79cdf2ea29). Para reverter após merge, usar revert do PR sem force push, preservando os dados locais.

## Escopo
- Central Etiquetas, caixas com códigos individuais e validade de congelamento calculada em 90 dias, histórico e reimpressão, demais etiquetas com modelos e editor simples/até 4 blocos, seleção por botões, gerenciamento, prévia ampliável, impressora.
- Produtos, quantidades, textos e dimensões idênticos à homologação v26.10.7. Não movimenta estoque.
- Novas chaves locais de caixas e modelos/histórico incluídas na exportação de backup. Dados de homologação NÃO são copiados para a produção. A migração de permissão de etiquetas usa a permissão de forneamento se ainda não existir, preservando permissões explícitas.
- Rotina antiga de Bluetooth para baldes/massas mantida integralmente; envio estrito somente para o novo módulo. Manifesto, Rules, configuração Firebase, App Check e receitas de main preservados.

## Validação
- Testes de regressão de produção, testes de etiquetas (Node e navegador), proteção contra inclusão de Ponto/destino de homologação, sintaxe, IDs, cache, ativos e totais de receitas.
- Totais de referência R1 15464, R2 15690, R3 15544, R4 15564, R5 15714 g, Receita Teste 15448 g. Conferir execução do CI antes de merge.

## Próximos passos
- Verificar deploy Pages após merge; conferir versão/cache em Android, sem limpar dados do site. Testar uma etiqueta física antes de lotes maiores; configurações nativas seguem experimentais.
- Ponto segue em homologação; futuras mudanças de Ponto exigem aprovação independente.
- Próxima evolução: estabilidade/velocidade Bluetooth e reimpressão múltipla.
