---
description: Analyze brownfield projects (existing codebases). Scan, document, identify patterns, tech debt, and generate roadmap.
---

// turbo-all

# /analyze-project - Brownfield Project Analysis

**Versão**: 1.0  
**Tipo**: Entry Point  
**Use Case**: Documentar projetos legados

---

## 📋 Overview

Workflow para **projetos existentes** (brownfield). Gera documentação completa automaticamente.

**Input**: Path do projeto (root directory)

**Output**:
- ✅ Architecture documentation
- ✅ Component map
- ✅ Tech debt report
- ✅ Refactoring roadmap

**Duração**: 20-60min (dependendo do tamanho)

---

## 🔄 Workflow (5 Phases)

### Phase 1: Codebase Scan

```yaml
phase_1_scan:
  agent: code-archaeologist (custom skill)
  
  actions:
    - scan_directory:
        path: {project_root}
        exclude: [node_modules, .git, dist, build]
    
    - detect:
        - tech_stack (package.json, requirements.txt, etc)
        - file_structure
        - dependencies
        - entry_points
    
    - metrics:
        - loc (lines of code)
        - file_count
        - complexity
  
  output: scan-report.md
```

---

### Phase 2: Architecture Analysis

```yaml
phase_2_analysis:
  agent: architect
  
  actions:
    - identify_patterns:
        - layering (MVC, Clean, etc)
        - design_patterns
        - api_structure
    
    - create_diagrams:
        - component_diagram (Mermaid)
        - data_flow
        - dependency_graph
  
  output: architecture-discovered.md
```

---

### Phase 3: Tech Debt Identification

```yaml
phase_3_tech_debt:
  skills:
    - tech-debt-analysis
    - vulnerability-scanner
  
  checks:
    - security: dependency vulnerabilities
    - code_quality: duplications, complexity
    - patterns: anti-patterns, code smells
    - performance: N+1 queries, memory leaks
  
  output: tech-debt-report.md
```

---

### Phase 4: Recommendations

```yaml
phase_4_recommendations:
  agent: tech-lead (orchestrator)
  
  actions:
    - prioritize_issues:
        criteria: [severity, impact, effort]
    
    - suggest_refactorings:
        - quick_wins (< 4h)
        - medium_effort (1-2 weeks)
        - long_term (sprints)
  
  output: recommendations.md
```

---

### Phase 5: Refactoring Roadmap

```yaml
phase_5_roadmap:
  agent: project-planner
  
  actions:
    - create_roadmap:
        sprints: 3-6
        stories: generated from recommendations
    
    - estimate:
        method: story_points
        velocity: assume 15-20 points/week
  
  gate: USER_APPROVAL_ROADMAP
    options:
      - approve_and_start: trigger /orchestrate
      - save_for_later: export roadmap
```

---

## 📊 Output Structure

```
docs/
├── analysis/
│   ├── scan-report.md
│   ├── architecture-discovered.md
│   ├── tech-debt-report.md
│   ├── recommendations.md
│   └── refactoring-roadmap.md
```

---

## 🎯 Use Cases

**Scenarios**:
1. ✅ Herdou projeto legacy sem documentação
2. ✅ Onboarding de novo dev (entender código)
3. ✅ Planning de refactoring
4. ✅ Auditoria de qualidade

---

## 🧪 Example

```bash
USER: /analyze-project ./legacy-ecommerce

[Phase 1: Scan]
✅ 245 arquivos, 45,000 LOC
✅ Stack: React 16, Express 4, MongoDB
✅ Dependencies: 87 (12 outdated)

[Phase 2: Analysis]
✅ Pattern: MVC (loose)
✅ 32 componentes React
✅ Diagram gerado

[Phase 3: Tech Debt]
⚠️ 15 vulnerabilities (3 high)
⚠️ 23% code duplication
⚠️ Avg complexity: 18 (target < 10)

[Phase 4: Recommendations]
Quick Wins (12h):
- Update dependencies
- Remove dead code (8 files)

Long-term (3 sprints):
- Migrate React 16 → 18
- Add TypeScript
- Refactor auth module

[Phase 5: Roadmap]
3 sprints, 95 story points
USER: "Aprovar roadmap?" → ✅ Sim

[Start /orchestrate com roadmap]
```

---

**Versão**: 1.0  
**Status**: ✅ Sprint 2
