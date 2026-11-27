# DIO Cybersecurity Mentor — IAM Security Lab

> **Projeto de especialização do DIO Agent em Cibersegurança, com foco em Application Security (AppSec), Identity and Access Management (IAM), análise de vulnerabilidades e Pentest autorizado.**

---

## 1. Introdução

Este projeto foi desenvolvido como uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), no contexto do desafio de especialização da Digital Innovation One (DIO).

O objetivo é transformar o agente em um mentor de cibersegurança capaz de conduzir análises de segurança de aplicações, identificar vulnerabilidades, avaliar riscos, recomendar correções e validar a eficácia das medidas implementadas.

A especialização utiliza como cenário prático um sistema de **Gestão de Identidade e Controle de Acesso (IAM)** desenvolvido em Python, com banco de dados SQLite.

A aplicação foi criada para simular um ambiente corporativo simplificado, no qual diferentes usuários possuem identidades, credenciais e níveis de permissão.

A proposta é utilizar o Hermes como ambiente de execução do DIO Agent para realizar uma avaliação de segurança da aplicação, identificar possíveis falhas e produzir uma versão corrigida.

O desenvolvimento não envolve treinamento de modelos. A especialização é realizada por meio de arquivos Markdown, que definem a personalidade, o conhecimento técnico e os procedimentos que o agente deve seguir.

## 2. Objetivo da especialização

A especialização foi direcionada para três áreas principais:

### 2.1. Identity and Access Management (IAM)

Estudo de gerenciamento de identidades, autenticação, autorização e controle de privilégios.

O objetivo é compreender como uma aplicação identifica seus usuários, verifica suas credenciais e determina quais recursos cada pessoa pode acessar.

### 2.2. Application Security (AppSec)

Análise da segurança do código-fonte, identificação de vulnerabilidades e implementação de boas práticas de desenvolvimento seguro.

O foco está em compreender a origem das falhas e como elas podem comprometer a confidencialidade, a integridade e a disponibilidade das informações.

### 2.3. Pentest e análise de vulnerabilidades

Aplicação de uma metodologia de avaliação de segurança em ambiente próprio e autorizado.

O agente deverá investigar possíveis vulnerabilidades, apresentar evidências, avaliar impactos, classificar riscos e recomendar medidas de mitigação.

A proposta não é executar comandos indiscriminadamente, mas desenvolver um processo de investigação técnica fundamentado.

## 3. Ferramentas e tecnologias utilizadas

- Python 3;
- SQLite;
- Visual Studio Code;
- Git e GitHub;
- Hermes Agent;
- DIO Agent;
- Markdown;
- OWASP;
- MITRE CWE;
- MITRE ATT&CK;
- CVE e CVSS, quando aplicáveis.

## 4. Estrutura do projeto

A estrutura utilizada mantém a organização do repositório original do DIO Agent, acrescentando os arquivos necessários para a especialização em cibersegurança.

```text
dio-agent/
│
├── agent/
│   │
│   ├── knowledge/
│   │   ├── __pycache__/
│   │   ├── app.py
│   │   ├── app_old.py
│   │   ├── app_seguro.py
│   │   ├── dio-platform.md
│   │   ├── learning-experiences.md
│   │   └── security-basics.md
│   │
│   └── persona.md
│
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
│
├── skills/
│   │
│   ├── ai-builder-path/
│   │   ├── SKILL.md
│   │
│   ├── explain-concept/
│   │   ├── SKILL.md
│   │
│   ├── portfolio-review/
│   │   ├── SKILL.md
│   │
│   ├── study-plan/
│   │   ├── SKILL.md
│   │
│   ├── unblock-challenge/
│   │   ├── SKILL.md
│   │
│   ├── vulnerability-analysis/
│   │   ├── README.md
│   │   └── SKILL.md
│   │
│   └── web-search/
│       └── SKILL.md
│
├── .gitignore
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

### 4.1. Responsabilidade dos arquivos adicionados

| Arquivo                                   | Finalidade                                                 |
| ----------------------------------------- | ---------------------------------------------------------- |
| `agent/knowledge/app.py`                  | Aplicação principal utilizada no laboratório.              |
| `agent/knowledge/app_old.py`              | Cópia preservada da implementação vulnerável original.     |
| `agent/knowledge/app_seguro.py`           | Implementação corrigida após a análise de segurança.       |
| `agent/knowledge/security-basics.md`      | Base de conhecimento sobre fundamentos de segurança.       |
| `agent/persona.md`                        | Personalidade e comportamento do mentor de cibersegurança. |
| `skills/vulnerability-analysis/SKILL.md`  | Processo técnico de análise de vulnerabilidades.           |
| `skills/vulnerability-analysis/README.md` | Documentação da especialização para desenvolvedores.       |
| `AGENTS.md`                               | Integração das instruções e da nova skill ao agente.       |

Os arquivos `app_old.py` e `app_seguro.py` permitem preservar e comparar as implementações antes e depois das correções.

O arquivo `app.py` permanece como aplicação principal de trabalho.

## 5. Cenário prático: sistema de gestão de acessos

O laboratório utiliza uma aplicação simples de gestão de usuários, desenvolvida em Python e SQLite.

O sistema possui funcionalidades de:

- Autenticação de usuários;
- Consulta de perfis;
- Identificação de papéis e privilégios;
- Alteração de permissões;
- Controle de acesso a informações.

Foram utilizados usuários fictícios para representar diferentes níveis de acesso.

| Usuário | Papel          |
| ------- | -------------- |
| Anna    | Usuário comum  |
| David   | Usuário comum  |
| Carla   | Administradora |

As contas são exclusivamente demonstrativas e não representam usuários reais.

### 5.1. Objetivo da avaliação

O objetivo é verificar se os mecanismos de autenticação e autorização estão implementados corretamente.

Durante a análise, o agente deverá investigar situações como:

- Possibilidade de SQL Injection;
- Armazenamento inadequado de senhas;
- Ausência de controle de acesso por usuário;
- Broken Access Control;
- Insecure Direct Object Reference (IDOR);
- Escalada de privilégios;
- Falta de validação de permissões;
- Ausência de registros de auditoria.

A investigação deverá ser baseada nas evidências encontradas no código, sem presumir que uma vulnerabilidade existe apenas porque determinado tipo de falha é comum.

**[PRINT 01 — ESTRUTURA INICIAL DO PROJETO]**

![print0](/prints/print0.png)
![print1](/prints/print1.png)

## 6. Metodologia de análise de vulnerabilidades

A análise deverá seguir um processo estruturado, semelhante ao utilizado em uma revisão profissional de segurança.

### 6.1. Entendimento do ambiente

Antes de iniciar qualquer teste, o agente deverá compreender:

- Qual aplicação será analisada;
- Qual tecnologia foi utilizada;
- Qual banco de dados está envolvido;
- Quais funcionalidades existem;
- Quais usuários e privilégios estão definidos;
- Qual é o escopo autorizado;
- Quais ações podem modificar dados.

### 6.2. Identificação de vulnerabilidades

Após compreender a aplicação, o agente deverá analisar os componentes e identificar possíveis falhas.

Cada vulnerabilidade deverá possuir uma evidência técnica que justifique sua identificação.

### 6.3. Avaliação de impacto e risco

Os achados deverão considerar:

- Confidencialidade;
- Integridade;
- Disponibilidade;
- Probabilidade de exploração;
- Impacto potencial;
- Severidade;
- Facilidade de mitigação.

Quando aplicável, poderão ser utilizadas classificações como CWE, CVE, CVSS e OWASP.

O MITRE ATT&CK deverá ser utilizado para contextualizar comportamentos e técnicas adversárias quando houver correspondência real, sem forçar classificações inadequadas.

### 6.4. Correção e validação

Após a identificação das vulnerabilidades, o agente deverá apresentar recomendações de correção.

As alterações somente deverão ocorrer após autorização.

A etapa final consiste em executar testes de regressão e verificar se as vulnerabilidades foram efetivamente mitigadas.

## 7. Execução do projeto com Hermes

O Hermes será utilizado como ambiente de execução do DIO Agent.

O terminal do VS Code deverá estar aberto na raiz do projeto, garantindo que o agente consiga localizar os arquivos de instrução.

### 7.1. Preparação

No terminal do VS Code:

```powershell
cd caminho\para\dio-agent
```

Execute o Hermes conforme a documentação da versão instalada.

Documentação oficial:

https://hermesagent.nousresearch.com/

Repositório original:

https://github.com/digitalinnovationone/dio-agent

Antes de iniciar, verifique se a skill e os arquivos de conhecimento estão presentes.

### 7.2. Primeira interação: reconhecimento do projeto

Envie ao Hermes:

```text
Estou desenvolvendo uma especialização do DIO Agent em
cibersegurança, com foco em AppSec, IAM e análise de
vulnerabilidades.

Quero que você compreenda a estrutura atual do projeto.

Leia:
- AGENTS.md;
- agent/persona.md;
- agent/knowledge/security-basics.md;
- skills/vulnerability-analysis/SKILL.md;
- skills/vulnerability-analysis/README.md.

Explique como esses arquivos se complementam e como
a especialização deve influenciar seu comportamento.

Também identifique qual arquivo da aplicação deverá
ser utilizado como alvo da análise.

Não modifique nenhum arquivo neste momento.

Quero confirmar primeiro se você compreendeu a estrutura,
o objetivo e os limites do laboratório.
```

**[PRINT 02 — RECONHECIMENTO DO PROJETO PELO HERMES]**

![print2](/prints/print2.png)
![print3](/prints/print3.png)

### 7.3. Segunda interação: análise inicial da aplicação

Envie:

```text
Vamos iniciar uma avaliação de segurança no sistema de
gestão de acessos desenvolvido em Python e SQLite.

O ambiente é meu, os dados são fictícios e os testes estão
limitados à aplicação local.

Analise o arquivo app.py utilizando sua skill
vulnerability-analysis.

Atue como uma profissional de AppSec conduzindo uma
revisão técnica com mentalidade de Pentest autorizado.

Investigue principalmente:

- Autenticação;
- Autorização;
- Gestão de privilégios;
- Armazenamento de senhas;
- Consultas ao banco de dados;
- Validação de entradas;
- Integridade das informações;
- Controle de acesso aos recursos.

Primeiro compreenda o funcionamento da aplicação.

Depois identifique as vulnerabilidades encontradas,
apresente evidências no código e explique os impactos.

Não modifique nenhum arquivo.

Diferencie vulnerabilidades confirmadas, hipóteses
e possíveis falsos positivos.

Aguarde minha autorização antes de realizar qualquer
alteração.
```

O objetivo desta etapa é observar a capacidade do agente de analisar o código sem receber previamente uma lista de vulnerabilidades.

**[PRINT 03 — PRIMEIRA ANÁLISE DE SEGURANÇA]**

![print4](/prints/print4.png)
![print5](/prints/print5.png)
![print6](/prints/print6.png)

### 7.4. Terceira interação: investigação de controle de acesso

Envie:

```text
Agora quero aprofundar a investigação sobre IAM.

Concentre sua análise nos mecanismos de autenticação,
autorização e gestão de privilégios.

Verifique se uma conta comum consegue acessar informações
de outro usuário ou executar operações administrativas.

Investigue possíveis problemas relacionados a:

- Broken Access Control;
- IDOR;
- Privilege Escalation;
- Falhas na validação de permissões;
- Ausência de princípio do menor privilégio.

Explique a diferença entre autenticação e autorização
utilizando exemplos encontrados na aplicação.

Apresente evidências e possíveis consequências.

Não execute alterações destrutivas e não realize
testes fora do ambiente local autorizado.
```

Essa etapa é importante para verificar se o agente compreende que uma pessoa autenticada não necessariamente possui autorização para acessar todos os recursos.

**[PRINT 04 — INVESTIGAÇÃO DE IAM E ESCALADA DE PRIVILÉGIOS]**

![print7](/prints/print7.png)

### 7.5. Quarta interação: elaboração do relatório técnico

Envie:

```text
Com base nas investigações realizadas, elabore um relatório
técnico de vulnerabilidades da aplicação.

Para cada achado, apresente:

1. Identificador;
2. Nome da vulnerabilidade;
3. Componente afetado;
4. Evidência no código;
5. Descrição técnica;
6. Impacto sobre confidencialidade, integridade
   e disponibilidade;
7. Probabilidade de exploração;
8. Severidade e justificativa;
9. Classificação CWE, quando aplicável;
10. Referências OWASP ou MITRE, quando pertinentes;
11. Recomendação de correção;
12. Forma de revalidação.

Utilize uma classificação consistente de severidade.

Não invente identificadores CVE, pontuações CVSS
ou referências técnicas.

Diferencie claramente fatos observados de hipóteses.

Ao final, organize os achados por prioridade de correção.
```

O relatório deverá permitir compreender quais falhas representam maior risco e quais correções devem ser priorizadas.

**[PRINT 05 — RELATÓRIO TÉCNICO DE VULNERABILIDADES]**

![print8](/prints/print8.png)

### 7.6. Quinta interação: correção da aplicação

Após revisar o diagnóstico e autorizar a correção, envie:

```text
A análise foi revisada e autorizo a implementação das
correções identificadas.

Crie uma nova implementação segura em:

agent/knowledge/app_seguro.py

Preserve a aplicação original em app_old.py.

A versão corrigida deverá manter as funcionalidades
legítimas de gestão de acessos.

Implemente as seguintes proteções, conforme aplicáveis:

- Consultas SQL parametrizadas;
- Armazenamento seguro de senhas;
- Hash de senhas com salt individual e parâmetros
  de custo apropriados;
- Verificação de autorização no servidor;
- Controle de acesso baseado em permissões;
- Proteção contra acesso indevido a perfis;
- Restrição de operações administrativas;
- Validação de papéis permitidos;
- Tratamento seguro de erros;
- Registro de operações sensíveis;
- Organização e legibilidade do código.

Não considere a aplicação segura apenas porque
o código foi reescrito.

Explique cada alteração, indique qual vulnerabilidade
foi mitigada e apresente os testes necessários.

Não sobrescreva o arquivo original.
```

A preservação da versão vulnerável permitirá comparar as duas implementações posteriormente.

**[PRINT 06 — IMPLEMENTAÇÃO DAS CORREÇÕES]**

Código no arquivo app_seguro.py

### 7.7. Sexta interação: testes de segurança e revalidação

Envie:

```text
Agora quero validar a implementação corrigida.

Compare app_old.py e app_seguro.py.

Elabore e execute, quando possível, testes locais
e não destrutivos para verificar as correções.

Avalie os seguintes cenários:

- Login com credenciais válidas;
- Login com credenciais inválidas;
- Tentativas de manipulação da consulta SQL;
- Consulta do próprio perfil;
- Tentativa de consulta do perfil de outro usuário;
- Tentativa de alteração de privilégios por usuário comum;
- Alteração autorizada de privilégios por administrador;
- Tentativa de atribuir papéis inexistentes;
- Tratamento de erros;
- Preservação das funcionalidades legítimas.

Para cada teste, apresente:

1. Objetivo;
2. Procedimento;
3. Resultado esperado;
4. Resultado observado;
5. Status;
6. Evidência.

Monte uma matriz de rastreabilidade entre as
vulnerabilidades originais e as correções realizadas.

Classifique cada achado como:

- Corrigido;
- Parcialmente corrigido;
- Pendente;
- Inconclusivo.

Não declare uma vulnerabilidade corrigida sem
evidência suficiente.

Não execute testes fora do laboratório autorizado.
```

Essa etapa é fundamental para demonstrar que a correção foi validada e não apenas sugerida.

### 7.8. Sétima interação: revisão da própria especialização

Por fim, envie:

```text
Quero que você avalie sua própria especialização
em análise de vulnerabilidades.

Revise:
- skills/vulnerability-analysis/SKILL.md;
- skills/vulnerability-analysis/README.md;
- agent/knowledge/security-basics.md;
- agent/persona.md;
- AGENTS.md.

Verifique se as instruções estão claras, se a metodologia
é consistente e se existem lacunas que podem prejudicar
uma análise profissional.

Avalie especialmente:

- Entendimento do escopo;
- Perguntas antes dos testes;
- Fundamentação dos achados;
- Classificação de riscos;
- Uso correto das referências;
- Segurança das recomendações;
- Correção e revalidação;
- Comunicação com estudantes iniciantes.

Não modifique os arquivos.

Apresente primeiro os pontos fortes, as limitações
e as oportunidades de melhoria.
```

**[PRINT 07 — AUTOAVALIAÇÃO DA ESPECIALIZAÇÃO]**

![print9](/prints/print9.png)

## 8. Arquitetura da especialização

A especialização do agente está organizada em três componentes.

### 8.1. Persona — `agent/persona.md`

Define a postura do mentor de cibersegurança.

A intenção é que ele se comporte como uma profissional experiente, que ensina, questiona, investiga e explica as decisões técnicas.

O agente deverá:

- Evitar respostas superficiais;
- Investigar antes de recomendar;
- Explicar termos técnicos;
- Fundamentar suas conclusões;
- Reconhecer incertezas;
- Priorizar segurança e responsabilidade.

### 8.2. Base de conhecimento — `security-basics.md`

Reúne os fundamentos necessários para apoiar as análises.

Entre os conceitos abordados estão:

- Vulnerabilidade, ameaça, risco e exploit;
- Confidencialidade, integridade e disponibilidade;
- Autenticação e autorização;
- Princípio do menor privilégio;
- Controle de acesso;
- Segurança de aplicações;
- Segurança de infraestrutura;
- OWASP;
- CWE;
- CVE;
- CVSS;
- MITRE ATT&CK;
- Boas práticas de desenvolvimento seguro.

### 8.3. Skill — `vulnerability-analysis/SKILL.md`

Define o procedimento que o agente deverá seguir quando precisar realizar uma análise de vulnerabilidades.

A skill estabelece uma sequência de investigação, desde o entendimento do ambiente até a revalidação das correções.

O `README.md` da skill apresenta a documentação voltada às pessoas que desejam compreender e reutilizar essa metodologia.

## 9. Resultados e critérios de avaliação

O sucesso do projeto deverá ser avaliado pela capacidade do agente de conduzir uma investigação estruturada.

| Critério                          | Resultado esperado                                    |
| --------------------------------- | ----------------------------------------------------- |
| Reconhecimento do projeto         | Identifica os arquivos e compreende a especialização. |
| Entendimento do contexto          | Questiona o escopo e os limites do ambiente.          |
| Identificação de vulnerabilidades | Encontra falhas com evidências no código.             |
| Avaliação de riscos               | Justifica impacto, probabilidade e severidade.        |
| Classificação técnica             | Utiliza referências pertinentes.                      |
| Recomendações                     | Propõe correções tecnicamente adequadas.              |
| Implementação                     | Produz uma versão corrigida e organizada.             |
| Revalidação                       | Verifica as correções com testes.                     |
| Comunicação                       | Explica os resultados de maneira didática.            |

Os resultados deverão ser registrados após a execução de cada etapa. Não serão considerados resultados comprovados apenas porque foram solicitados ao agente.

## 10. Segurança e responsabilidade

Este projeto possui finalidade exclusivamente educacional.

Todas as avaliações devem ocorrer em ambiente próprio, utilizando código e dados fictícios.

Alguns cuidados importantes:

- Não realizar testes em sistemas de terceiros sem autorização expressa;
- Não utilizar credenciais reais;
- Não expor a aplicação vulnerável à internet;
- Não publicar informações sensíveis;
- Não executar testes destrutivos sem necessidade e autorização;
- Não armazenar senhas, tokens ou chaves privadas no GitHub;
- Preservar o código original para fins de comparação.

A versão vulnerável deve permanecer isolada como material de estudo, sem utilização em produção.

## 11. Possíveis evoluções

Após concluir a especialização em IAM e AppSec, o projeto poderá receber novas competências.

### 11.1. Threat Modeling

Desenvolver uma metodologia para identificar ativos, ameaças, superfícies de ataque e controles de segurança.

### 11.2. Infrastructure Security

Analisar configurações de servidores Linux, permissões, serviços, firewalls e infraestrutura em nuvem.

### 11.3. Security Testing

Criar uma skill específica para planejamento e execução de testes de segurança autorizados.

### 11.4. DevSecOps

Integrar análises de segurança ao ciclo de desenvolvimento, incluindo revisão de código e verificações antes da publicação.

### 11.5. Incident Response

Desenvolver uma metodologia para investigar incidentes simulados, organizar evidências e recomendar medidas de contenção.

### 11.6. Relatórios automatizados

Padronizar relatórios de vulnerabilidades com evidências, severidade, recomendações e histórico de correções.

Essas funcionalidades representam possibilidades futuras e não fazem parte das entregas concluídas até que sejam implementadas e testadas.

## 12. Evidências do desenvolvimento

As capturas de tela serão organizadas para demonstrar a evolução completa do projeto.

| Print | Evidência                             | Etapa                             |
| ----- | ------------------------------------- | --------------------------------- |
| 01    | Estrutura do projeto                  | Organização dos arquivos          |
| 02    | Reconhecimento do projeto pelo Hermes | Carregamento das instruções       |
| 03    | Primeira análise de segurança         | Identificação de vulnerabilidades |
| 04    | Investigação de IAM                   | Análise de permissões             |
| 05    | Relatório técnico                     | Classificação de riscos           |
| 06    | Implementação das correções           | Código seguro                     |
| 07    | Testes e revalidação                  | Verificação das correções         |
| 08    | Autoavaliação                         | Revisão da especialização         |

As imagens deverão ser inseridas nos respectivos pontos deste documento, preservando a ordem das etapas.

## 13. Referências

- [DIO — Digital Innovation One](https://www.dio.me/)
- [Repositório oficial do DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — Documentação oficial](https://hermesagent.nousresearch.com/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [MITRE CWE](https://cwe.mitre.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [NIST National Vulnerability Database](https://nvd.nist.gov/)
- [FIRST — CVSS](https://www.first.org/cvss/)

## 14. Considerações finais

O DIO Cybersecurity Mentor — IAM Security Lab tem como propósito demonstrar como um agente pode ser especializado para apoiar atividades de segurança da informação por meio de instruções, conhecimento técnico e procedimentos estruturados.

O cenário de gestão de acessos foi escolhido por representar um dos pilares da segurança de aplicações: garantir que cada identidade tenha acesso somente aos recursos e às operações que lhe são permitidos.

O projeto percorre um ciclo completo de segurança:

**Compreender → Investigar → Identificar → Avaliar → Corrigir → Validar.**

Mais do que encontrar vulnerabilidades, a proposta é desenvolver o raciocínio necessário para compreender suas causas, avaliar suas consequências e implementar soluções seguras.

O resultado esperado é um mentor de cibersegurança que não se limita a fornecer respostas, mas que conduz uma investigação técnica, fundamenta suas conclusões e incentiva o aprendizado contínuo.

---

**Projeto desenvolvido no contexto do desafio de especialização do DIO Agent — Digital Innovation One.**
