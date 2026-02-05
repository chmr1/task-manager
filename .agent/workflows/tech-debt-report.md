---
description: Quick tech debt scan and report. Faster version of /analyze-project focused only on debt identification.
---

// turbo-all

# /tech-debt-report - Quick Tech Debt Analysis

**Versão**: 1.0  
**Tipo**: Quick Scan  
**Duração**: 2-5min ⚡

---

## 📋 Overview

**Quick mode** de `/analyze-project` focado APENAS em tech debt.

**Input**: Project path

**Output**: Prioritized tech debt report

**Use Cases**:
- ✅ Sprint planning (identify blockers)
- ✅ Pre-deployment check
- ✅ Weekly health check

---

## 🔄 Workflow (Single Phase)

```yaml
tech_debt_scan:
  skills:
    - vulnerability-scanner
    - code-review-checklist
    - tech-debt-analysis
  
  parallel_checks:
    security:
      - npm audit / pip-audit
      - OWASP dependency check
    
    quality:
      - lint (ESLint, PyLint)
      - complexity analysis
      - code duplication detection
    
    performance:
      - bundle size analysis
      - N+1 query detection
      - memory leak patterns
  
  output:
    format: markdown
    sections:
      - critical_issues (P0 - blocker)
      - high_priority (P1 - fix soon)
      - medium_priority (P2 - next sprint)
      - low_priority (P3 - backlog)
```

---

## 📊 Report Format

```markdown
# Tech Debt Report

**Project**: {project_name}
**Scan Date**: 2026-02-05
**Total Issues**: 47

## 🚨 Critical (P0) - 3 issues

1. **Security**: RCE vulnerability in express@4.17.1
   - Severity: HIGH
   - Fix: Update to 4.18.2
   - Effort: 30min

## ⚠️ High Priority (P1) - 12 issues

...

## 📈 Metrics

- Technical Debt Ratio: 23% (target < 15%)
- Code Duplication: 18%
- Avg Complexity: 15 (target < 10)

## 🎯 Recommended Actions (Next Sprint)

1. Update dependencies (2h)
2. Refactor auth module (8h)
3. Add unit tests for payment (12h)
```

---

## 🎯 Auto-Run Scripts

```yaml
scripts_invoked:
  - .agent/skills/vulnerability-scanner/scripts/security_scan.py
  - .agent/skills/vulnerability-scanner/scripts/dependency_analyzer.py
  - .agent/skills/lint-and-validate/scripts/lint_runner.py
  - .agent/skills/performance-profiling/scripts/bundle_analyzer.py
```

**All auto-run** (turbo-all enabled)

---

## 📊 Comparison

| Workflow | Duration | Depth | Output |
|----------|----------|-------|--------|
| /analyze-project | 20-60min | Full | 5 docs |
| /tech-debt-report | 2-5min ⚡ | Debt only | 1 doc |

**Use tech-debt-report** quando:
- Tempo limitado
- Só precisa saber "o que está quebrado"
- Sprint planning rápido

**Use analyze-project** quando:
- Projeto novo/legacy
- Precisa documentação completa
- Planning de refactoring long-term

---

## 🧪 Example

```bash
USER: /tech-debt-report .

[Scanning... 2min]

✅ Report gerado: tech-debt-report.md

Summary:
- 🚨 3 critical issues
- ⚠️ 12 high priority
- 📋 32 medium/low

Top 3 Actions:
1. Update express (30min)
2. Fix XSS in search (2h)
3. Remove dead code (1h)

Total Effort (Critical+High): 16h
```

---

**Versão**: 1.0  
**Status**: ✅ Sprint 2
