# DIO Agent — Especialização em Segurança (AppSec Mentor)

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) com uma especialização em análise de vulnerabilidades, feita inteiramente por arquivos (skill + conhecimento + persona) — **nenhum modelo foi treinado**.

## A especialização e por quê

Adicionei uma skill (`vulnerability-analysis`) que faz o agente se comportar como um analista de AppSec de verdade: em vez de responder "aqui está o código corrigido" na primeira mensagem, ele **pergunta o contexto**, **avalia impacto, probabilidade e severidade** no mesmo formato sempre (para permitir comparar casos) e só depois orienta a correção.

Escolhi esse foco porque é o comportamento que mais diferencia um mentor de segurança de um gerador de respostas prontas: segurança de verdade começa em entender o cenário, não em aplicar um patch genérico.

## Arquivos criados/alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | O roteiro que o agente segue (regras, sem respostas prontas) |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para humanos |
| `agent/knowledge/security-basics.md` | Vocabulário: vulnerabilidade, ameaça, risco, tríade CIA, CWE/OWASP/MITRE ATT&CK |
| `agent/persona-trecho.md` | Trecho para colar em `agent/persona.md` do repositório base |
| `agents-md-trecho.md` | Linha para colar na tabela de skills do `AGENTS.md` do repositório base |
| `app.py` | App de teste com SQL Injection proposital (CWE-89) |
| `app_fixed.py` | Mesmo app corrigido com consulta parametrizada |

> Este repositório contém os arquivos da especialização e os exemplos de teste. Para rodar, clone também o [repositório base do DIO Agent](https://github.com/digitalinnovationone/dio-agent) e copie estes arquivos para dentro dele, nos caminhos indicados acima.

## Como rodar

1. Instale o Hermes seguindo o README do [repositório base do DIO Agent](https://github.com/digitalinnovationone/dio-agent).
2. Clone o repositório base e copie para dentro dele:
   - `skills/vulnerability-analysis/` (pasta inteira)
   - `agent/knowledge/security-basics.md`
   - cole o conteúdo de `agent/persona-trecho.md` no `agent/persona.md` existente
   - cole a linha de `agents-md-trecho.md` na tabela de skills do `AGENTS.md`
3. Copie `app.py` e `app_fixed.py` para a raiz do projeto.
4. Abra um terminal **na pasta do projeto** (o Hermes só encontra os arquivos se for aberto ali) e rode o Hermes.
5. Peça ao agente, como especialista em AppSec, para analisar `app.py`.

## Testando o cenário de SQL Injection

`app.py` tem um login que monta a query concatenando a entrada do usuário:

```python
query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

Ao pedir a análise, o agente (seguindo a skill) deve:
1. Perguntar o contexto antes de sugerir qualquer correção.
2. Apontar a falha e classificá-la (CWE-89, OWASP A03:2021 Injection).
3. Explicar conceitualmente a exploração (ex.: entrada `' OR '1'='1' --` burlando o login).
4. Citar a técnica correspondente do MITRE ATT&CK, quando aplicável.
5. Propor a correção: consulta parametrizada (ver `app_fixed.py`).

Depois de aplicar a correção, pedi uma nova análise ao agente para confirmar que a falha foi mitigada — prints de antes e depois em `/images`.

## Melhoria escolhida

Entre as sugestões do desafio, escolhi **padronizar o formato da análise** (impacto, probabilidade e severidade sempre na mesma estrutura — ver a tabela na seção "Etapa 3" de `SKILL.md`), para permitir comparar vulnerabilidades diferentes de forma consistente ao longo do tempo.

## Reflexão

A parte mais interessante de especializar o agente só com arquivos Markdown é perceber que a "inteligência" adicionada não veio de nenhum treinamento — veio de **deixar explícito o processo de raciocínio** que um profissional segue. A skill não dá respostas prontas; ela obriga o agente a seguir etapas, da mesma forma que um checklist obriga uma pessoa a não pular passos sob pressão.

## Estrutura

```
.
├── README.md
├── app.py
├── app_fixed.py
├── agent/
│   ├── persona-trecho.md
│   └── knowledge/
│       └── security-basics.md
├── agents-md-trecho.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── images/
    ├── 01-analise-vulneravel.png
    ├── 02-contexto-perguntado.png
    └── 03-analise-corrigida.png
```

## Referências

- [Repositório base DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CWE — Common Weakness Enumeration](https://cwe.mitre.org/)

---

Projeto desenvolvido por Ryan Vieira ([ryanvieira01-cyber](https://github.com/ryanvieira01-cyber)).
