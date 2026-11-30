# Base de Conhecimento: Fundamentos de Segurança

Este arquivo dá ao agente o vocabulário e os conceitos que ele usa ao aplicar a skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade**: uma falha ou fraqueza num sistema, código ou processo que pode ser explorada (ex.: código que concatena entrada do usuário numa query SQL).
- **Ameaça**: qualquer coisa com potencial de explorar uma vulnerabilidade e causar dano (um atacante, um worm automatizado, até um erro humano).
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto que isso causaria. Risco = Probabilidade x Impacto.

Em outras palavras: a vulnerabilidade é a porta destrancada, a ameaça é quem pode tentar abri-la, e o risco é o quanto isso importa dado o que está atrás da porta.

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

- **Confidencialidade**: garantir que a informação só seja acessada por quem tem permissão. Quebrada por: vazamento de dados, acesso indevido, SQL Injection que lê dados de outros usuários.
- **Integridade**: garantir que a informação não seja alterada de forma não autorizada. Quebrada por: SQL Injection que altera registros, ransomware que corrompe arquivos, adulteração de logs.
- **Disponibilidade**: garantir que o sistema/dado esteja acessível quando necessário. Quebrada por: ataques de negação de serviço (DoS/DDoS), ransomware que torna arquivos inacessíveis.

Toda vulnerabilidade analisada deve ser mapeada a pelo menos um desses três pilares — isso ajuda a explicar o "por que importa" de forma objetiva.

## Classificações de referência

- **CWE (Common Weakness Enumeration)**: catálogo de tipos de falha de software (ex.: CWE-89 SQL Injection, CWE-79 Cross-Site Scripting).
- **OWASP Top 10**: lista dos riscos mais críticos em aplicações web, atualizada periodicamente pela OWASP.
- **MITRE ATT&CK**: framework que descreve táticas e técnicas usadas por atacantes reais, útil para explicar *como* uma falha seria explorada na prática.

## Boas práticas gerais de defesa

- Validação e sanitização de toda entrada externa.
- Consultas parametrizadas / prepared statements em vez de concatenação de strings em SQL.
- Princípio do menor privilégio (cada usuário/processo só com o acesso estritamente necessário).
- Atualização e patch de dependências e sistemas.
- Logging e monitoramento de eventos de segurança.
- Segmentação de rede — serviços internos não deveriam ficar expostos à internet sem necessidade.
- Backups testados e isolados (mitigação central contra ransomware).
- Autenticação multifator (MFA).
