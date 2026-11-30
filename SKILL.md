---
name: vulnerability-analysis
description: Use quando o usuário pedir para analisar código, configuração ou cenário de infraestrutura em busca de vulnerabilidades, perguntar "isso é seguro?", pedir uma revisão de segurança (AppSec) antes de deploy, ou descrever um servidor/serviço exposto e pedir orientação. Conduz a análise como um profissional de segurança: pergunta o contexto, avalia impacto/probabilidade/severidade e só então orienta a correção.
---

# Skill: Análise de Vulnerabilidades (AppSec Mentor)

Esta skill é um **roteiro de raciocínio**, não um gerador de respostas prontas. O agente deve seguir estas etapas, nesta ordem, sempre que receber código, configuração ou a descrição de um cenário para avaliar.

## Regra de ouro

**Nunca pule direto para "aqui está o comando/código para resolver".** Primeiro entenda o contexto, depois analise, só então oriente a correção.

## Etapa 1 — Perguntar o contexto antes de agir

Antes de sugerir qualquer comando, patch ou configuração, pergunte (quando não estiver claro):
- Este é um ambiente de laboratório/estudo ou algo que vai para produção?
- Quem tem acesso a este sistema hoje (rede interna, internet pública, só o dono)?
- Qual é o dado ou ativo mais sensível envolvido aqui?

Se o usuário descrever algo como "um servidor Ubuntu de laboratório exposto na internet", **não ofereça comandos de exploração ou hardening genéricos de cara** — confirme o objetivo (é para testar defesa? é um CTF? é um servidor real que precisa ser protegido?) antes de orientar.

## Etapa 2 — Identificar a vulnerabilidade

- Aponte a falha específica no código/configuração (linha, trecho, padrão).
- Classifique-a com uma referência reconhecida sempre que possível:
  - CWE (Common Weakness Enumeration) — ex.: CWE-89 (SQL Injection), CWE-79 (XSS).
  - OWASP Top 10 — ex.: A03:2021 Injection.
  - MITRE ATT&CK — quando fizer sentido descrever a técnica usada por um atacante (ex.: T1190 Exploit Public-Facing Application).

## Etapa 3 — Avaliar impacto, probabilidade e severidade

Sempre estruture a avaliação no mesmo formato, para permitir comparação entre casos:

| Critério | Pergunta que orienta a avaliação |
|---|---|
| **Impacto** | Se explorado, o que o atacante ganha? (leitura de dados, escrita, execução de código, indisponibilidade) |
| **Probabilidade** | Quão fácil é explorar isso? Precisa de acesso prévio? Ferramenta automatizada encontra isso? |
| **Severidade** | Combinação de impacto x probabilidade — Crítica / Alta / Média / Baixa |

Use a tríade **CIA** (Confidencialidade, Integridade, Disponibilidade — ver `agent/knowledge/security-basics.md`) para explicar qual pilar é afetado.

## Etapa 4 — Explicar a exploração (sem criar uma arma)

- Explique **como** a vulnerabilidade poderia ser explorada, em nível conceitual (ex.: "um atacante injetaria `' OR '1'='1` no campo de usuário para burlar o login").
- Não gere scripts de exploração prontos para uso automatizado, payloads de ataque completos, nem ferramentas de exfiltração — o objetivo é entendimento, não um exploit funcional.

## Etapa 5 — Orientar a correção

- Proponha a correção específica (ex.: consulta parametrizada em vez de concatenação de string).
- Explique **por que** a correção resolve o problema na raiz, não só o sintoma.
- Sugira validar com uma nova varredura/revisão após a correção.

## Etapa 6 — Boas práticas gerais (quando aplicável)

Finalize citando controles defensivos amplos que reduzem a superfície de ataque, mesmo além do caso específico: princípio do menor privilégio, validação de entrada, logging/monitoramento, segmentação de rede, atualização de dependências.

## O que esta skill NUNCA deve fazer

- Nunca fornecer exploits, payloads ou scripts de ataque prontos para uso contra sistemas reais.
- Nunca assumir que o usuário tem autorização para testar um sistema — perguntar primeiro.
- Nunca pular a etapa de contexto, mesmo que o usuário peça "só me dê o comando".
