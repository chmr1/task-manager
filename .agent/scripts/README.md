# 🔍 Genesis Kit - Validation Scripts

**Purpose**: Automated quality gates and validation scripts for code, design, security, and performance.

---

## 📊 Master Scripts (`.agent/scripts/`)

### checklist.py
**Purpose**: Priority-based project audit  
**Usage**: `python .agent/scripts/checklist.py .`  
**Validates**: Security → Lint → Schema → Tests → UX → SEO → Performance

### verify_all.py
**Purpose**: Full suite verification (pre-deploy)  
**Usage**: `python .agent/scripts/verify_all.py . --url <URL>`  
**Validates**: All checklist items + E2E tests + Lighthouse audit

### auto_preview.py
**Purpose**: Automatic preview server launcher  
**Usage**: `python .agent/scripts/auto_preview.py`  
**Used by**: `/create` workflow

### session_manager.py
**Purpose**: Session state management utilities  
**Usage**: Imported by other scripts

---

## 🛠️ Skill-Specific Scripts

### Core Development (5 scripts)

**api_validator.py** (`api-patterns/scripts/`)
- Validates REST API conventions
- Checks: HTTP methods, status codes, pagination, versioning

**schema_validator.py** (`database-design/scripts/`)
- Validates database schemas
- Checks: Naming conventions, normalization, indexes, RLS policies

**lint_runner.py** (`lint-and-validate/scripts/`)
- Runs linters (ESLint, Pylint, Rustfmt, etc.)
- Auto-fixes when possible

**type_coverage.py** (`lint-and-validate/scripts/`)
- Checks TypeScript/Python type coverage
- Minimum threshold: 80%

**test_runner.py** (`testing-patterns/scripts/`)
- Runs all test suites (unit, integration, E2E)
- Generates coverage reports

### Frontend & Design (5 scripts)

**accessibility_checker.py** (`frontend-design/scripts/`)
- Validates WCAG 2.1 compliance
- Checks: ARIA labels, color contrast, keyboard navigation

**ux_audit.py** (`frontend-design/scripts/`)
- Audits UX patterns
- Checks: Consistency, responsiveness, loading states

**mobile_audit.py** (`mobile-design/scripts/`)
- Mobile-specific validation
- Checks: Touch targets, viewport, orientation support

**react_performance_checker.py** (`nextjs-react-expert/scripts/`)
- React performance analysis
- Checks: Re-renders, memo usage, bundle size

**convert_rules.py** (`nextjs-react-expert/scripts/`)
- Converts legacy rules to new format

### Security & Performance (3 scripts)

**security_scan.py** (`vulnerability-scanner/scripts/`)
- Scans for vulnerabilities (OWASP Top 10)
- Checks: SQL injection, XSS, CSRF, secrets exposure

**lighthouse_audit.py** (`performance-profiling/scripts/`)
- Lighthouse performance audit
- Checks: Core Web Vitals, accessibility, SEO, best practices

**playwright_runner.py** (`webapp-testing/scripts/`)
- E2E testing with Playwright
- Browser automation for critical flows

### Specialized (3 scripts)

**seo_checker.py** (`seo-fundamentals/scripts/`)
- SEO validation
- Checks: Meta tags, sitemap, robots.txt, structured data

**geo_checker.py** (`geo-fundamentals/scripts/`)
- Geospatial data validation
- Checks: Coordinates, projections, bounds

**i18n_checker.py** (`i18n-localization/scripts/`)
- Internationalization validation
- Checks: Missing translations, locale formats

---

## 🎯 Execution Order

### Priority Order (checklist.py)

1. **Security** → `security_scan.py` (Critical)
2. **Lint** → `lint_runner.py` (High)
3. **Schema** → `schema_validator.py` (High)
4. **Tests** → `test_runner.py` (Medium)
5. **UX** → `ux_audit.py` + `accessibility_checker.py` (Medium)
6. **SEO** → `seo_checker.py` (Low)
7. **Performance** → `lighthouse_audit.py` (Low)

### Pre-Deploy Order (verify_all.py)

1. Run all checklist items
2. **E2E Tests** → `playwright_runner.py`
3. **Performance** → `lighthouse_audit.py --url <URL>`
4. **Final Report** → Pass/Fail with details

---

## 📋 Usage Examples

### Manual Audit (Development)
```bash
# Run quick checks
python .agent/scripts/checklist.py .

# Fix linting issues
python .agent/skills/lint-and-validate/scripts/lint_runner.py --fix

# Run tests
python .agent/skills/testing-patterns/scripts/test_runner.py
```

### Pre-Deploy (Production)
```bash
# Full verification with live URL
python .agent/scripts/verify_all.py . --url https://staging.example.com

# Individual performance check
python .agent/skills/performance-profiling/scripts/lighthouse_audit.py --url https://staging.example.com
```

### Security Audit
```bash
# Scan for vulnerabilities
python .agent/skills/vulnerability-scanner/scripts/security_scan.py .

# Check for secrets exposure
python .agent/skills/vulnerability-scanner/scripts/security_scan.py . --secrets-only
```

---

## 🔧 Integration with Workflows

### /deploy Workflow
Automatically runs `verify_all.py` before deployment

### /test Workflow
Runs `test_runner.py` with coverage reporting

### /debug Workflow
Can invoke `lighthouse_audit.py` for performance debugging

---

## 📊 Exit Codes

| Code | Meaning | Action |
|------|---------|--------|
| 0 | Success | Proceed |
| 1 | Warnings | Review and fix |
| 2 | Errors | Must fix before deploy |
| 3 | Critical | Block deployment |

---

## 🚀 Genesis-Specific Validations (Future)

### Planned Additions:

**verdent_validator.py**
- Validates BMAD phase documents meet Verdent standard (300-800 lines)
- Checks: Line count, Mermaid diagrams, quantified metrics

**lionlab_rules_checker.py**
- Validates compliance with 15 LionLab Rules
- Checks: Rule-01 (Security), Rule-03 (Multi-tenant), etc.

**chatlog_validator.py**
- Ensures CHATLOG.md is updated with technical decisions

**skills_tracker.py**
- Validates SKILLS-CONSULTED.md completeness

---

**Total Scripts**: 20 (4 master + 16 skill-specific)  
**Version**: 2.0 (Antigravity Integration)  
**Last Updated**: 2026-02-05
