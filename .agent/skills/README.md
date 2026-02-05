# 🧠 Genesis Kit Skills Library

**Total Skills**: 37 modular skills from Antigravity Kit integration

---

## 📚 Skill Categories

### Core Development (12 skills)
- `api-patterns` - REST API design, versioning, pagination
- `architecture` - Clean Architecture, DDD, SOLID principles
- `bash-linux` - Linux shell scripting, automation
- `clean-code` - Code quality, refactoring, best practices
- `database-design` - Schema design, migrations, normalization
- `nodejs-best-practices` - Node.js patterns, async/await
- `powershell-windows` - Windows automation, scripting
- `python-patterns` - Python idioms, type hints, OOP
- `rust-pro` - Rust patterns, ownership, lifetimes 
- `nextjs-react-expert` - Next.js App Router, React Server Components
- `tailwind-patterns` - Tailwind utility patterns, responsive design
- `testing-patterns` - Unit, integration, E2E testing strategies

### Frontend & Design (3 skills)
- `frontend-design` - UI/UX patterns, component design
- `mobile-design` - Mobile-first, touch interactions, gestures
- `web-design-guidelines` - Web standards, accessibility, performance

### DevOps & Security (5 skills)
- `deployment-procedures` - CI/CD, release management, rollbacks
- `server-management` - Server configuration, monitoring, scaling
- `vulnerability-scanner` - Security scanning, OWASP Top 10
- `red-team-tactics` - Penetration testing, exploit research
- `lint-and-validate` - Code linting, static analysis, validation

### Testing & QA (3 skills)
- `tdd-workflow` - Test-Driven Development workflow
- `webapp-testing` - E2E testing with Playwright/Cypress
- `code-review-checklist` - Code review guidelines, PR templates

### Specialized (14 skills)
- `app-builder` - Full-stack app scaffolding, project generation
- `behavioral-modes` - Agent personas, communication styles
- `brainstorming` - Ideation, problem-solving frameworks
- `documentation-templates` - README, API docs, architecture docs
- `game-development` - Game engines, physics, multiplayer
- `geo-fundamentals` - Geospatial data, mapping, GIS
- `i18n-localization` - Internationalization, translations
- `intelligent-routing` - Automatic agent selection, domain detection
- `mcp-builder` - Model Context Protocol development
- `parallel-agents` - Multi-agent orchestration, task distribution
- `performance-profiling` - Performance analysis, optimization
- `plan-writing` - Project planning, task breakdown
- `seo-fundamentals` - SEO optimization, meta tags, sitemaps
- `systematic-debugging` - Debugging methodology, root cause analysis

---

## 🔍 Quick Reference

### By Use Case

**Web App Development**:  
`nextjs-react-expert`, `tailwind-patterns`, `frontend-design`, `api-patterns`, `database-design`

**Mobile App Development**:  
`mobile-design`, `frontend-design`, `api-patterns`, `testing-patterns`

**Backend API Development**:  
`api-patterns`, `nodejs-best-practices`, `python-patterns`, `database-design`, `architecture`

**Security & Testing**:  
`vulnerability-scanner`, `red-team-tactics`, `testing-patterns`, `tdd-workflow`, `webapp-testing`

**DevOps & Deployment**:  
`deployment-procedures`, `server-management`, `bash-linux`, `powershell-windows`

**Code Quality**:  
`clean-code`, `code-review-checklist`, `lint-and-validate`, `systematic-debugging`

---

## 📖 How to Use Skills

### 1. Skill Structure

Each skill folder contains:
- `SKILL.md` - Main documentation (frontmatter + detailed content)
- `scripts/` (optional) - Automation scripts related to the skill
- `references/` (optional) - Additional reference materials

### 2. Loading Protocol

**Agents should:**
1. Read `SKILL.md` frontmatter to check `name`, `description`, `version`
2. Load full content only when needed (on-demand loading)
3. Reference skills when making technical decisions

**Example frontmatter:**
```yaml
---
name: clean-code
description: Code quality practices, refactoring principles, and best practices
version: 1.0.0
---
```

### 3. Integration with Agents

Agents reference skills in their frontmatter:

```yaml
---
name: frontend-specialist
skills:
  - frontend-design
  - tailwind-patterns
  - nextjs-react-expert
---
```

---

## 🎯 Skill Dependencies

Some skills work best together:

- `architecture` + `clean-code` + `database-design` → Backend architecture
- `frontend-design` + `tailwind-patterns` + `nextjs-react-expert` → Frontend development
- `tdd-workflow` + `testing-patterns` + `webapp-testing` → Comprehensive testing
- `vulnerability-scanner` + `red-team-tactics` → Security audit

---

## 📊 Token Optimization

**Selective Loading Strategy:**
- Frontmatter only: ~50-100 tokens/skill
- Full content: ~1-3k tokens/skill
- **Recommendation**: Load headers first, then full content as needed

**Total token cost:**
- All 37 skills (full): ~40-100k tokens ❌
- Smart loading (5-10 skills): ~5-30k tokens ✅

---

## 📝 Legacy Genesis Skills

The original Genesis skills are preserved in:
- `01_methodology/` - BMAD methodology documentation
- `02_development/` - Architecture, async, design, test-first patterns
- `03_specialized/` - Data modeling, security, Telegram, UX accessibility

These may be migrated to the new modular format in future versions.

---

**Version**: 2.0 (Antigravity Integration)  
**Last Updated**: 2026-02-05  
**Maintainer**: Genesis Team
