---
description: BMAD workflow starting from existing Architecture. Skips PRD and Architecture, goes directly to Stories → Implementation.
---

# /bmad-from-architecture - Start from Existing Architecture

**Versão**: 1.0  
**Tipo**: Entry Point  
**Economia**: Skip PRD + Architecture (40-50% faster)

---

## 📋 Overview

Workflow para quando **Architecture já existe**. Ideal para:
- Projeto com design técnico aprovado
- Refactoring com nova arquitetura definida
- Migração planejada (monolith → microservices)

**Input**: Path para architecture.md existente

**Output**: Stories + Código implementado

**Duração**: 10-30min (vs 20-60min /auto-bmad)

---

## 🔄 Workflow (3 Phases)

### Phase 0: Architecture Validation

```yaml
phase_0_validation:
  actions:
    - read_architecture:
        path: {architecture_path}
        validation:
          - has_components: min 3
          - has_tech_stack: true
          - has_database_schema: recommended
    
    - summarize:
        output: arch_summary
```

**Gate 0**: Architecture confirmed?

---

### Phase 1: Stories Creation

**Agente**: `sm` (Scrum Master)

```yaml
phase_1_stories:
  agent: sm
  
  action: |
    Crie stories baseado APENAS em:
    - Architecture: {architecture_path}
    
    Inferir requisitos de negócio da arquitetura.
    
    Output: epics-and-stories.md
  
  gate: APPROVAL_STORIES
```

---

### Phase 2: Implementation

```yaml
phase_2_implementation:
  workflow: /orchestrate
  
  preparation:
    - agent: project-planner
    - create: PLAN.md (from architecture)
  
  execution:
    - multiagent: 4+ specialists
    - output: src/ + tests/
```

---

## 📊 Comparison

| Entry Point | Phases | Duration |
|-------------|--------|----------|
| /auto-bmad | 6 | 20-60min |
| /bmad-from-prd | 4 | 15-40min |
| /bmad-from-architecture | 3 | 10-30min ⚡ |

**Best for**: Fast implementation quando design está pronto.

---

**Versão**: 1.0  
**Status**: ✅ Sprint 2
