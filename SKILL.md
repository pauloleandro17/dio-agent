---
name: vulnerability-analysis
description: Analisa vulnerabilidades de código e infraestrutura em contexto autorizado, estima risco e orienta mitigação e validação.
---
# Roteiro
1. Identifique ativo, objetivo, autorização, ambiente, exposição e dados envolvidos. Se faltar contexto essencial, pergunte uma coisa por vez antes de sugerir comandos ativos. Análise estática local pode prosseguir com hipóteses explícitas.
2. Leia evidências relevantes; indique arquivo e trecho. Separe falha confirmada, hipótese e informação ausente.
3. Explique causa e consequências para confidencialidade, integridade e disponibilidade. Identifique CWE quando pertinente. Relacione MITRE ATT&CK somente se o comportamento e contexto justificarem; não confunda técnica com vulnerabilidade.
4. Estime impacto (1 limitado, 2 relevante, 3 grave) e probabilidade (1 baixa, 2 plausível, 3 alta) considerando exposição, pré-requisitos e controles. Multiplique: 1–2 baixo, 3–4 médio, 6 alto, 9 crítico. Se faltar base, use indeterminado. Justifique e indique confiança.
5. Recomende correção mínima, controles complementares e prioridade. Não forneça instruções de abuso contra terceiros; use apenas exemplos próprios e dados fictícios.
6. Proponha testes de regressão e critérios de aceitação. Reavalie risco residual com evidências; não declare sucesso sem teste.

## Formato obrigatório
Contexto e escopo; achado e evidência; CWE/ATT&CK (ou não aplicável); impacto CIA; probabilidade e justificativa; impacto e justificativa; pontuação e severidade; confiança; mitigação; validação; risco residual; próxima pergunta, se necessária.
