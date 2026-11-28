# DIO Cybersecurity Mentor — IAM Security Lab

> **Projeto de especialização do DIO Agent, com foco em AppSec, IAM, análise de vulnerabilidades e Pentest.**

---

## 1. Introdução

Este projeto foi desenvolvido como uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), no contexto do desafio de especialização da DIO.

O objetivo é transformar o agente em um mentor de cibersegurança focado em IAM.

A proposta é utilizar o Hermes como ambiente de execução do DIO Agent para realizar uma avaliação de segurança da aplicação, identificar possíveis falhas e produzir uma versão corrigida.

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

### 4. Responsabilidade dos arquivos adicionados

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

O laboratório utiliza uma aplicação simples de gestão de usuários.

- Autenticação de usuários;
- Consulta de perfis;
- Identificação de papéis e privilégios;
- Alteração de permissões;
- Controle de acesso a informações.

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

## 7. Execução do projeto com Hermes

O Hermes será utilizado como ambiente de execução do DIO Agent.

O terminal do VS Code deverá estar aberto na raiz do projeto, garantindo que o agente consiga localizar os arquivos de instrução.

### 7.1. Primeira interação: reconhecimento do projeto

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

## 8. Evidências do desenvolvimento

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

## 9. Conclusão

O projeto tem como propósito demonstrar como um agente pode ser especializado para apoiar atividades de segurança da informação por meio de instruções, conhecimento técnico e procedimentos estruturados.

O cenário de gestão de acessos foi escolhido por representar um dos pilares da segurança de aplicações: garantir que cada identidade tenha acesso somente aos recursos e às operações que lhe são permitidos.

O projeto percorre um ciclo completo de segurança:

**Compreender → Investigar → Identificar → Avaliar → Corrigir → Validar.**
