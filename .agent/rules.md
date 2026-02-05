# 🗺️ Mapa de Regras - Genesis

Este ficheiro é o ponto de entrada único para a inteligência operacional do agente. Ele funciona como um roteador, orientando a IA sobre quais ficheiros de regras carregar conforme o contexto da tarefa, garantindo a economia de tokens e a precisão técnica.

---

## 👑 Regra Mestra (O Maestro)

- **[rule-00-bmad-orchestration.md](rules/rule-00-bmad-orchestration.md)** **Gatilho**: Ativado obrigatoriamente no início de cada história ou após reset de chat.  
  **Função**: Governa o fluxo Business → Methods → Architecture → Design e a recuperação de estado via `SKILLS-CONSULTED.md`.

---

## 🛠️ Regras Técnicas (Consumo Sob Demanda)

O agente deve consultar este índice e carregar o conteúdo completo apenas das regras pertinentes ao ficheiro ou funcionalidade em desenvolvimento.

### 🔒 Segurança & Blindagem
- **[rule-01-security-isolation.md](rules/rule-01-security-isolation.md)**: Impede vazamento de privilégios e escrita direta no client-side (Zero Supabase Direct Writing).
- **[rule-03-multi-tenant-shield.md](rules/rule-03-multi-tenant-shield.md)**: Garante o isolamento de dados entre empresas usando obrigatoriamente `company_id`.
- **[rule-04-secrets-vault.md](rules/rule-04-secrets-vault.md)**: Gestão de chaves de API, encriptação em repouso e higienização de logs.
- **[rule-05-session-hardening.md](rules/rule-05-session-hardening.md)**: Configuração rigorosa de cookies (HttpOnly, Secure, SameSite) e proteção de sessão.
- **[rule-07-credential-hygiene.md](rules/rule-07-credential-hygiene.md)**: Padrões de hashing (bcrypt) e políticas de complexidade de senhas.

### ⚡ Performance & Arquitetura
- **[rule-02-async-performance.md](rules/rule-02-async-performance.md)**: Garante operações I/O não bloqueantes (Async First) e uso de Background Tasks para processos longos.
- **[rule-06-clean-architecture.md](rules/rule-06-clean-architecture.md)**: Separação de responsabilidades entre Routers (interface) e Services (lógica de negócio).
- **[rule-11-api-consistency.md](rules/rule-11-api-consistency.md)**: Padronização de rotas RESTful e estrutura de respostas de erro.
- **[rule-13-env-isolation.md](rules/rule-13-env-isolation.md)**: Segregação total de bases de dados e chaves entre Dev, Staging e Produção.

### 🧪 Qualidade & Manutenção
- **[rule-08-error-handling.md](rules/rule-08-error-handling.md)**: Tratamento de exceções com Contexto, Correlation IDs e proibição de erros silenciosos.
- **[rule-09-dependency-hygiene.md](rules/rule-09-dependency-hygiene.md)**: Critérios para adição de pacotes (popularidade, segurança e manutenção).
- **[rule-10-test-first.md](rules/rule-10-test-first.md)**: Metodologia TDD obrigatória com cobertura mínima de 80% em funções de negócio.
- **[rule-12-commit-discipline.md](rules/rule-12-commit-discipline.md)**: Uso de Conventional Commits para um histórico de projeto legível e auditável.
- **[rule-14-documentation-code.md](rules/rule-14-documentation-code.md)**: Documentação como código através de nomes descritivos e docstrings obrigatórios.

---

## 🎯 Instrução de Uso para o Agente

Sempre que carregar uma regra deste índice, registe a ação no ficheiro `SKILLS-CONSULTED.md` da história ativa para garantir que a sua "mentalidade técnica" seja preservada em caso de reset de sessão.

---
**Versão**: 2.1 (Genesis Edition)
**Estado**: Ativo