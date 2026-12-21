# DIO Agent — Cybersecurity Mentor

Especialização educacional do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em AppSec e gestão de vulnerabilidades. O objetivo é ensinar a investigar evidências, avaliar riscos e validar correções, sem treinamento de modelos.

## Integração com a base oficial
Este pacote contém a extensão, não uma cópia integral do upstream. Crie um fork público da base oficial, clone seu fork e copie os arquivos deste pacote para a raiz. Preserve o README, AGENTS e persona originais antes de mesclar: os arquivos fornecidos são versões independentes mínimas; para preservar as skills originais, execute `python integrar.py /caminho/do/fork` a partir da pasta extraída, em vez de sobrescrever manualmente. O integrador acrescenta a nova linha à tabela existente e a seção de segurança à persona, copia os novos arquivos e salva este README como README.md, preservando o anterior como README-upstream.md.

## Arquivos
- `skills/vulnerability-analysis/SKILL.md`: roteiro de análise e classificação.
- `skills/vulnerability-analysis/README.md`: guia da habilidade.
- `agent/knowledge/security-basics.md`: conceitos e controles.
- `agent/persona.md`: postura do mentor.
- `AGENTS.md`: registro e acionamento da skill.
- `app.py` e `app_corrigido.py`: exemplos SQLite locais, sem servidor.
- `test_app.py`: testes de regressão da versão corrigida.
- `docs-security/validacao.md`: cenários e evidências esperadas.
- `images/README.md`: instruções de captura de evidências.
- `integrar.py`: integração com o fork.

## Execução no Hermes
Instale e configure o Hermes conforme https://hermes-agent.nousresearch.com/docs (incluindo provedor de modelo). Abra a raiz do fork no VS Code, abra o terminal integrado e execute `hermes`. Confirme que o diretório contém AGENTS.md. Solicite a leitura da persona, da base de segurança e da skill se necessário. Não publique chaves de API.

## Laboratório
Python 3.10+; apenas biblioteca padrão. Execute `python app.py`, `python app_corrigido.py` e `python -m unittest -v test_app`. Os exemplos usam dados fictícios em memória. Não exponha o exemplo vulnerável na rede. Não são modelos de autenticação de produção.

## Melhoria: matriz de risco
Impacto e probabilidade recebem notas de 1 a 3. Produto 1–2: baixo; 3–4: médio; 6: alto; 9: crítico. Sem evidências suficientes, classifique como indeterminado. Trata-se de uma matriz didática, não CVSS. A skill exige justificativas, confiança e reavaliação após correção.

## Validação e evidências
Os testes Python verificam o comportamento local; a execução no Hermes e os prints devem ser realizados pelo estudante. Consulte `docs-security/validacao.md`. Não confunda exemplos esperados com saídas reais.

## Referências
- https://cwe.mitre.org/data/definitions/89.html
- https://attack.mitre.org/techniques/T1190/
- https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- https://github.com/digitalinnovationone/dio-agent
