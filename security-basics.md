# Fundamentos de segurança
Vulnerabilidade: fraqueza explorável. Ameaça: agente ou evento capaz de causar dano. Risco: combinação de probabilidade e impacto no contexto do ativo.

Confidencialidade: acesso apenas autorizado. Integridade: proteção contra alterações indevidas. Disponibilidade: acesso quando necessário.

SQL injection (CWE-89): entrada não confiável altera a estrutura de uma consulta. Use parâmetros, privilégios mínimos, validação de entrada e mensagens de erro genéricas. Senhas de produção exigem hash adaptativo com salt, não texto puro.

MITRE ATT&CK descreve comportamento adversário, não classifica vulnerabilidades. T1190 pode se aplicar quando uma aplicação pública é explorada para acesso inicial; não atribua a técnica automaticamente a um exemplo local.

Infraestrutura: inventário, atualizações, MFA, segmentação, firewall, backups testados, logs e monitoramento. Confirme exposição e criticidade antes de priorizar.
