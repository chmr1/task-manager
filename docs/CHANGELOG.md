# 📜 Changelog - Histórico de Entregas

Todas as mudanças notáveis neste projeto serão documentadas aqui.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

---

## [Unreleased]

### 🎯 Próximas Funcionalidades
- Features futuras a serem planejadas

---

## [1.5.0] - 2026-02-05 🎉

### 👥 Integração Genesis + Antigravity - Fase 5: Agentes Especializados (FINAL)

#### Added
- **20 Specialized Agents** from Antigravity Kit (`.agent/agents/`)
  - **Development (4)**: backend-specialist, database-architect, frontend-specialist, mobile-developer
  - **Quality (4)**: debugger, test-engineer, qa-automation-engineer, performance-optimizer
  - **Security (2)**: security-auditor, penetration-tester
  - **Management (4)**: product-manager, product-owner, project-planner, orchestrator
  - **Specialized (6)**: game-developer, seo-specialist, devops-engineer, code-archaeologist, documentation-writer, explorer-agent

- **Integration Documentation** (`.agent/INTEGRATION-COMPLETE.md`)
  - Executive summary of all 5 phases
  - Metrics: +311% skills, +200% agents, ∞ workflows/scripts
  - Complete capabilities added
  - Recommended next steps (short/medium/long term)

#### Changed
- **Total Agents**: 30 (10 Genesis + 20 Antigravity)
- Agent ecosystem now covers: Development, Testing, Security, Management, Game Dev, SEO, DevOps
- Complete specialist coverage for all domains

#### Documentation
- **INTEGRATION-COMPLETE.md** - Celebration document with full integration summary
- Quick reference guides for workflows, skills, scripts, and agents

#### Performance
- **Specialist Coverage**: 100% (all major domains covered)
- **Genesis Methodology**: Preserved (BMAD, Verdent, 15 LionLab Rules)
- **Antigravity Agility**: Integrated (Workflows, Auto-Routing, Automation)

---

## 🎊 INTEGRATION COMPLETE - Version 1.5.0

**All 5 Phases Successfully Implemented:**
- ✅ Phase 1: Workflows (8 slash commands)
- ✅ Phase 2: Auto-Routing (intelligent agent selection)
- ✅ Phase 3: Modular Skills (37 specialized skills)
- ✅ Phase 4: Validation Scripts (20 automated scripts)
- ✅ Phase 5: Specialized Agents (20 additional agents)

**Genesis Kit now combines:**
- 🏗️ **Methodology Depth** (BMAD, Verdent-Grade, LionLab Rules)
- ⚡ **Operational Agility** (Workflows, Auto-Routing, Automation)

---

## [1.4.0] - 2026-02-05

### 🔍 Integração Genesis + Antigravity - Fase 4: Scripts de Validação

#### Added
- **4 Master Validation Scripts** (`.agent/scripts/`)
  - `checklist.py` - Priority-based project audit (Security → Lint → Schema → Tests → UX → SEO → Performance)
  - `verify_all.py` - Full suite verification for pre-deploy (all checks + E2E + Lighthouse)
  - `auto_preview.py` - Automatic preview server launcher (used by `/create` workflow)
  - `session_manager.py` - Session state management utilities

- **16 Skill-Specific Scripts** (already included in skills)
  - **Core Dev(5)**: api_validator, schema_validator, lint_runner, type_coverage, test_runner
  - **Frontend (5)**: accessibility_checker, ux_audit, mobile_audit, react_performance_checker, convert_rules
  - **Security (3)**: security_scan, lighthouse_audit, playwright_runner
  - **Specialized (3)**: seo_checker, geo_checker, i18n_checker

- **Scripts Documentation** (`.agent/scripts/README.md`)
  - Complete catalog of all 20 scripts
  - Execution priority order
  - Usage examples and exit codes
  - Integration with workflows (`/deploy`, `/test`, `/debug`)

#### Changed
- Validation scripts now integrated with slash command workflows
- Quality gates automated via `checklist.py` execution order

#### Performance
- **Total Scripts**: 20 (4 master + 16 skill-specific)
- **Exit Codes**: 0 (Success) | 1 (Warnings) | 2 (Errors) | 3 (Critical/Block)

---

## [1.3.0] - 2026-02-05

### 📚 Integração Genesis + Antigravity - Fase 3: Skills Modulares

#### Added
- **37 Modular Skills** (`.agent/skills/`)
  - 12 Core Development: api-patterns, architecture, bash-linux, clean-code, database-design, nodejs-best-practices, powershell-windows, python-patterns, rust-pro, nextjs-react-expert, tailwind-patterns, testing-patterns
  - 3 Frontend & Design: frontend-design, mobile-design, web-design-guidelines
  - 5 DevOps & Security: deployment-procedures, server-management, vulnerability-scanner, red-team-tactics, lint-and-validate
  - 3 Testing & QA: tdd-workflow, webapp-testing, code-review-checklist
  -14 Specialized: app-builder, behavioral-modes, brainstorming, documentation-templates, game-development, geo-fundamentals, i18n-localization, intelligent-routing, mcp-builder, parallel-agents, performance-profiling, plan-writing, seo-fundamentals, systematic-debugging

- **Modular Skill Structure** - Each skill now has:
  - `SKILL.md` with frontmatter (name, description, version)
  - Optional `scripts/` directory for automation
  - Optional `references/` directory for supplementary materials

#### Changed
- `.agent/skills/README.md` - Completely rewritten with concise categorization
- Skill loading protocol: Frontmatter first (~50-100 tokens), full content on-demand (~1-3k tokens)
- **Token optimization**: ~40-100k tokens (all skills) → ~5-30k tokens (smart loading)

#### Documentation
- Skills organized by category (Core Dev, Frontend, DevOps, Testing, Specialized)
- Quick reference by use case (Web App, Mobile, Backend, Security, DevOps, Code Quality)
- Legacy Genesis skills preserved in `01_methodology/`, `02_development/`, `03_specialized/`

---

## [1.2.0] - 2026-02-05

### 🧠 Integração Genesis + Antigravity - Fase 2: Auto-Routing

#### Added
- **Intelligent Agent Routing System** (`.agent/skills/intelligent-routing/`)
  - Análise automática de requisições do usuário
  - Seleção automática de agentes especializados baseada em domínio
  - Protocolo de anúncio transparente: `🤖 Applying knowledge of @[agent]...`
  - Matriz de seleção com 12+ domínios mapeados (Security, Frontend, Backend, Mobile, etc.)
  - Detecção de complexidade: Simple (1 agente) | Moderate (2-3 agentes) | Complex (orchestrator)

- **Agent Routing Checklist** em `.agent/rules/GEMINI.md`
  - 4 verificações obrigatórias antes de qualquer código/design
  - Protocolo de carregamento de skills do frontmatter do agente
  - Integração com Socratic Gate para tasks complexas

#### Changed
- `.agent/rules/GEMINI.md` - Protocolo INTELLIGENT AGENT ROUTING ativo por padrão
- Agentes agora são selecionados automaticamente sem necessidade de menção explícita `@agent`
- Usuários ainda podem override automação mencionando agente explicitamente

#### Performance
- Análise de domínio: ~50-100 tokens adicionais por request
- Economia geral de tokens: Reduz back-and-forth e re-trabalho

---

## [1.1.0] - 2026-02-05

### 🚀 Integração Genesis + Antigravity - Fase 1: Workflows

#### Added
- **8 Workflows via Slash Commands** (`.agent/workflows/`)
  - `/brainstorm` - Exploração estruturada de ideias com comparação de 3+ opções
  - `/create` - Criação de aplicações com orquestração automática de agentes
  - `/orchestrate` - Coordenação multi-agente (mínimo 3 agentes, 2 fases obrigatórias)
  - `/plan` - Planejamento de projeto via project-planner agent
  - `/debug` - Investigação sistemática de problemas com hipóteses e prevenção
  - `/test` - Geração e execução de testes (unit, integration, E2E)
  - `/deploy` - Deploy em produção com pre-flight checks e health verification
  - `/bmad-full` (NOVO) - Ciclo completo BMAD com padrão Verdent e quality gates

#### Changed
- Estrutura de comandos agora suporta tanto workflows (`/command`) quanto comandos de agentes (`*command`)
- Workflows Antigravity adaptados para manter compatibilidade com metodologia BMAD do Genesis

#### Documentation
- 8 arquivos de workflow com documentação completa de uso, exemplos e princípios

---

## [1.0.0] - 2026-02-04

### 🎉 Inicialização do Projeto Genesis

#### Added
- Estrutura completa do framework Genesis
  - Pasta `.agent/` com rules (15 regras), skills (9 skills) e templates
  - Pasta `docs/` com estrutura hierarquizada (01-05)
  - MANIFESTO.md como ponto de entrada para agentes e desenvolvedores
  - ARCHITECTURE.md com template completo de documentação arquitetural
  
- **Regra Zero (BMAD Orchestration)**
  - Metodologia Business → Methods → Architecture → Design
  - Padrão Verdent (profundidade Enterprise de 300-800 linhas por fase)
  - Fase 0 (Pre-flight Check) para recuperação de contexto

- **15 Regras Técnicas** (Rule-00 a Rule-14)
  - Segurança: Security Isolation, Multi-tenant Shield, Secrets Vault, Session Hardening, Credential Hygiene
  - Performance: Async Performance, Clean Architecture, API Consistency, Env Isolation
  - Qualidade: Error Handling, Dependency Hygiene, Test-First, Commit Discipline, Documentation as Code

- **9 Skills Modulares**
  - Metodologia: bmad-method
  - Desenvolvimento: architecture-patterns, async-patterns, design-patterns, test-first
  - Especialização: data-modeling, security-hardening, telegram-patterns, ux-accessibility

- **Templates de História BMAD**
  - fase_1_business.md (contexto de negócio e KPIs)
  - fase_2_methods.md (comparação de 3+ abordagens)
  - fase_3_architecture.md (diagramas Mermaid e contratos)
  - fase_4_design.md (código, testes e DoD)
  - _SKILLS-CONSULTED.md (memória de longo prazo)

#### Documentation
- README.md na raiz com instruções de exclusão pós-clone
- docs/MANIFESTO.md expandido com FAQ, exemplos práticos, checklist e antipadrões
- docs/ARCHITECTURE.md com template Enterprise completo
- docs/CHATLOG.md para registro de decisões importantes
- docs/CHANGELOG.md (este arquivo)
- docs/README.md como índice de navegação rápida

#### Infrastructure
- Estrutura de pastas numeradas (01-05) para organização lógica
- Sistema de recuperação de contexto via SKILLS-CONSULTED.md
- Consumo sob demanda de skills e regras (economia de tokens)

---

## Template de Entrada (Use para próximas versões)

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added (Novas Funcionalidades)
- Historia-XXX: [Descrição breve]
- [Outra feature]

### Changed (Mudanças em Features Existentes)
- [Mudança 1]
- [Mudança 2]

### Fixed (Correções de Bugs)
- [Bug 1] (#issue-number)
- [Bug 2]

### Removed (Features Removidas)
- [Feature deprecada]

### Security (Patches de Segurança)
- [Vulnerabilidade corrigida]

### Deprecated (Features que serão removidas)
- [Feature obsoleta]
```

---

## 📊 Estatísticas de Versão

| Versão | Data | Histórias | Linhas de Código | Cobertura de Testes |
|--------|------|-----------|------------------|---------------------|
| 1.0.0 | 2026-02-04 | 0 | 0 | 0% |
| | | | | |

---

## 🏷️ Convenções de Versionamento

### Formato: MAJOR.MINOR.PATCH

- **MAJOR**: Mudanças incompatíveis na API
- **MINOR**: Novas funcionalidades compatíveis com versão anterior
- **PATCH**: Correções de bugs compatíveis

### Exemplos:
- `1.0.0 → 1.0.1`: Bugfix (PATCH)
- `1.0.1 → 1.1.0`: Nova feature compatível (MINOR)
- `1.1.0 → 2.0.0`: Breaking change (MAJOR)

---

## 🔗 Links Úteis

- [Repositório](https://github.com/seu-usuario/genesis)
- [Issues](https://github.com/seu-usuario/genesis/issues)
- [Pull Requests](https://github.com/seu-usuario/genesis/pulls)
- [Releases](https://github.com/seu-usuario/genesis/releases)

---

**Mantenedor**: Equipe Genesis  
**Última Atualização**: 2026-02-04
