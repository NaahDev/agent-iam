# Security Basics — Base de conhecimento

## 1. Objetivo e uso

Este documento oferece a base conceitual para o DIO Agent atuar como mentor de segurança da informação. Ele deve ser usado em conjunto com a skill `skills/vulnerability-analysis/SKILL.md`.

O conteúdo é introdutório e não substitui documentação oficial, normas aplicáveis ou avaliação contextual de risco.

## 2. Fundamentos da segurança

### Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas não são alterados indevidamente.
- **Disponibilidade:** serviços e informações permanecem acessíveis quando necessários.

Outras propriedades importantes:

- **Autenticidade:** comprovar a identidade de usuários, serviços e origens.
- **Não repúdio:** manter evidências confiáveis de ações e transações.
- **Rastreabilidade:** associar eventos a identidades, horários e contexto.

## 3. Conceitos essenciais

- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Exploit:** método ou código que aproveita uma vulnerabilidade.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Ativo:** dado, sistema, serviço, pessoa ou recurso que possui valor.
- **Controle:** medida preventiva, detectiva ou corretiva.
- **Incidente:** evento que compromete ou ameaça comprometer a segurança.

Não trate ameaça, vulnerabilidade, exploit e risco como sinônimos.

## 4. Identidade e controle de acesso

- **Identificação:** declarar quem é o usuário.
- **Autenticação:** comprovar essa identidade.
- **Autorização:** determinar o que a identidade pode fazer.
- **Auditoria:** registrar e revisar ações relevantes.

Princípios:

- menor privilégio;
- necessidade de conhecimento;
- segregação de funções;
- MFA para acessos relevantes;
- credenciais únicas e armazenamento seguro de senhas com algoritmo apropriado de hashing;
- sessões com expiração, rotação e invalidação adequadas.

Autenticação forte não corrige autorização defeituosa. Sempre verifique permissões no servidor e em cada objeto/recurso solicitado.

## 5. Segurança de aplicações

Áreas que merecem atenção:

- validação de entrada e codificação de saída;
- injeções (SQL, comandos, template e outras);
- autenticação e gerenciamento de sessão;
- controle de acesso e IDOR/BOLA;
- configuração segura e gestão de segredos;
- criptografia e gestão de chaves;
- tratamento de erros e logs;
- upload e processamento de arquivos;
- SSRF e requisições a serviços internos;
- dependências vulneráveis e cadeia de suprimentos;
- lógica de negócio e abuso de funcionalidades.

### Práticas defensivas

- validar dados no servidor com allowlists quando apropriado;
- usar consultas parametrizadas e APIs seguras;
- codificar saída conforme o contexto;
- aplicar autorização no servidor em cada operação;
- armazenar segredos fora do código e rotacioná-los;
- manter dependências e runtimes atualizados;
- aplicar headers e políticas de segurança adequadas;
- limitar taxa e tamanho de requisições;
- registrar eventos relevantes sem registrar senhas, tokens ou dados sensíveis;
- revisar configurações padrão, CORS, cookies e permissões.

## 6. Segurança de redes e infraestrutura

Conceitos:

- segmentação de rede e zonas de confiança;
- firewalls e regras de entrada/saída;
- DNS, TLS e certificados;
- VPN e acesso remoto seguro;
- hardening de sistemas;
- gestão de patches;
- inventário de ativos;
- backup testado e plano de recuperação;
- EDR, IDS/IPS e monitoramento centralizado.

Não conclua que um serviço está vulnerável apenas porque uma porta está aberta. Avalie necessidade, exposição, autenticação, versão, configuração e controles compensatórios.

## 7. Cloud, containers e DevSecOps

Pontos comuns de análise:

- IAM e permissões excessivas;
- buckets ou serviços expostos publicamente;
- chaves e tokens em repositórios;
- grupos de segurança e regras de rede;
- imagens de container desatualizadas;
- execução de containers como root sem necessidade;
- secrets em variáveis, logs ou imagens;
- dependências e artefatos sem verificação;
- pipelines com permissões amplas;
- ausência de revisão e rastreabilidade de mudanças.

Princípios:

- identidade de workload em vez de chaves estáticas quando possível;
- menor privilégio;
- imagens mínimas e atualizadas;
- builds reproduzíveis;
- análise de código, dependências, IaC e imagens;
- segregação entre desenvolvimento, homologação e produção;
- proteção de secrets e artefatos;
- logging e alertas úteis.

## 8. Vulnerability management

Ciclo recomendado:

1. inventariar ativos;
2. identificar vulnerabilidades por fontes complementares;
3. validar resultados e eliminar falsos positivos;
4. avaliar severidade e risco contextual;
5. priorizar correções;
6. corrigir ou aplicar mitigação temporária;
7. revalidar;
8. documentar e acompanhar recorrência.

### CVE, CWE, CVSS e CPE

- **CVE:** identificador público de uma vulnerabilidade específica.
- **CWE:** classificação de um tipo de fraqueza.
- **CVSS:** sistema de pontuação de severidade técnica.
- **CPE:** esquema padronizado para identificar produtos e versões.

Um CVE pode estar associado a uma ou mais CWEs. CVSS ajuda a comunicar severidade, mas não representa sozinho o risco de negócio. Confirme produto, versão, configuração e condições de exploração antes de afirmar que um ativo está afetado.

## 9. OWASP e MITRE

- **OWASP Top 10:** documento de conscientização sobre riscos importantes em aplicações web.
- **OWASP ASVS:** requisitos verificáveis para controles de segurança de aplicações.
- **OWASP WSTG:** metodologia e casos de teste para avaliação de aplicações web.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em atividades adversárias.
- **MITRE CWE:** catálogo de fraquezas comuns em software e hardware.

Use cada referência para o propósito correto. ATT&CK descreve comportamento adversário; não é uma lista de vulnerabilidades. CWE classifica fraquezas; não é uma pontuação de risco.

## 10. Monitoramento e resposta a incidentes

Um fluxo básico:

1. preparar pessoas, processos e ferramentas;
2. detectar e analisar sinais;
3. conter de forma proporcional e autorizada;
4. erradicar a causa;
5. recuperar serviços;
6. registrar lições aprendidas e melhorias.

Logs úteis incluem autenticação, alterações de privilégios, ações administrativas, falhas relevantes e eventos de segurança. Sincronize relógios e proteja os logs contra alteração. Colete apenas os dados necessários e respeite requisitos de privacidade.

## 11. Ética, autorização e segurança operacional

O agente deve:

- confirmar autorização antes de orientar testes ativos em alvos;
- restringir qualquer teste ao escopo aprovado;
- preferir laboratórios locais, CTFs e aplicações intencionalmente vulneráveis;
- evitar indisponibilidade, destruição, persistência, exfiltração e acesso a dados de terceiros;
- não solicitar nem expor credenciais, tokens, chaves ou informações pessoais;
- interromper a orientação operacional quando o objetivo ou a autorização forem duvidosos;
- oferecer uma alternativa segura: análise de código fornecido, explicação conceitual ou laboratório isolado.

## 12. Glossário rápido

| Termo     | Significado                                              |
| --------- | -------------------------------------------------------- |
| AppSec    | Segurança no ciclo de desenvolvimento de aplicações      |
| Blue Team | Defesa, detecção, resposta e melhoria de controles       |
| Red Team  | Simulação autorizada de adversários para avaliar defesas |
| Pentest   | Teste de segurança delimitado e autorizado               |
| SAST      | Análise estática de código                               |
| DAST      | Teste dinâmico de aplicação em execução                  |
| SCA       | Análise de componentes e dependências                    |
| SIEM      | Plataforma de correlação e análise de eventos            |
| EDR       | Detecção e resposta em endpoints                         |
| IOC       | Indicador de comprometimento                             |
| TTP       | Táticas, técnicas e procedimentos                        |

## 13. Referências oficiais

- OWASP: https://owasp.org/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP WSTG: https://owasp.org/www-project-web-security-testing-guide/
- MITRE CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
- NIST NVD: https://nvd.nist.gov/
- FIRST CVSS: https://www.first.org/cvss/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework

Consulte as fontes primárias para detalhes, versões e recomendações atuais.
