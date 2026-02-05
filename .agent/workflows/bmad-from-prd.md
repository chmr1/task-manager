---
description: BMAD workflow starting from existing PRD. Skips PRD creation, goes directly to Architecture → Stories → Implementation.
---

# /bmad-from-prd - Start from Existing PRD

**Versão**: 1.0  
**Tipo**: Entry Point  
**Integração**: Usa `/orchestrate` para implementation

---

## 📋 Overview

Workflow para quando **PRD já existe** (criado manualmente ou por outro processo). Economiza Phase 1, indo direto para Architecture.

**Input**: Path para PRD.md existente

**Output**:
- ✅ Architecture document
- ✅ Stories refinadas
- ✅ Código implementado (via /orchestrate)
- ✅ Testes validados

**Duração Estimada**: 15-40min (vs 20-60min do /auto-bmad completo)

---

## 🎯 Use Cases

**Quando usar**:
1. ✅ PRD já validado por PM/stakeholder
2. ✅ Especificações vindas de cliente externo
3. ✅ Documentação legada que precisa implementação
4. ✅ PRD gerado por outra ferramenta

**Quando NÃO usar**:
- ❌ Prompt vago sem documentação
- ❌ Projeto completamente novo (use `/auto-bmad`)

---

## 🔄 Workflow (4 Phases)

```yaml
workflow:
  id: bmad-from-prd
  version: 1.0
  entry_point: true
  
input_schema:
  prd_path:
    type: string
    format: absolute_path
    validation: file_exists()
  
  example: "docs/01_Planejamento/projectX/PRD.md"

integrations:
  patterns:
    - approval-gate
    - state-manager
    - agent-router
  
  workflows:
    - /orchestrate
```

---

## Phase 0: PRD Validation

**Objetivo**: Validar PRD existente antes de prosseguir

```yaml
phase_0_validation:
  trigger: always
  
  actions:
    - read_prd:
        path: {prd_path}
        validation:
          - has_personas: true
          - has_requirements: min 5
          - has_tech_stack: true
    
    - summarize:
        output: prd_summary (usado em fases seguintes)
```

**Gate 0**: User confirms PRD is correct
- Opções: ✅ Confirmed | ✏️ Edit PRD | 🔄 Use /auto-bmad instead

---

## Phase 1: Architecture Design

**Agente**: `architect` (via agent-router)

```yaml
phase_1_architecture:
  agent_selection:
    pattern: agent-router
    params:
      task_type: create_architecture
      context:
        bmad_mode: true
        prd_path: {prd_path}
  
  action: |
    Crie fase-3-architecture.md baseado em:
    - PRD fornecido: {prd_path}
    - Não pergunte sobre requisitos (estão no PRD)
    
    Obrigatório:
    - Diagrama Mermaid
    - Database schema
    - API contracts
    - Component structure
  
  gate:
    pattern: approval-gate
    config:
      gate_id: BMAD_FROM_PRD_ARCH
      artifact_path: fase-3-architecture.md
      next_phase: phase_2_stories
```

---

## Phase 2: Stories Creation

**Agente**: `sm` (Scrum Master)

```yaml
phase_2_stories:
  agent: sm
  
  action: |
    Crie epics e stories baseado em:
    - PRD: {prd_path}
    - Architecture: fase-3-architecture.md
    
    Output: epics-and-stories.md
  
  gate:
    pattern: approval-gate
    config:
      gate_id: BMAD_FROM_PRD_STORIES
      next_phase: phase_3_refinement
```

---

## Phase 3: Stories Refinement

**Agente**: `po` (Product Owner)

```yaml
phase_3_refinement:
  agent: po
  
  strategy:
    mode: selective
    user_choice: |
      Quantas stories refinar?
      1. Todas (12 stories) - 60min
      2. Amostra (2-3 stories) - 15min
      3. Nenhuma, ir direto para implementation
  
  action: |
    Para cada story selecionada:
    - Criar historia-XXX/
    - 4 fases BMAD (business, methods, architecture, design)
  
  gate:
    pattern: approval-gate
    config:
      gate_id: BMAD_FROM_PRD_IMPL_START
      options:
        custom:
          - id: start_implementation
            label: "✅ Iniciar Implementation"
```

---

## Phase 4: Implementation (via /orchestrate)

**Integration**: `/orchestrate` (reutilizado)

```yaml
phase_4_implementation:
  workflow: /orchestrate
  
  preparation:
    agent: project-planner
    action: |
      Crie PLAN.md baseado em:
      - PRD: {prd_path}
      - Architecture: fase-3-architecture.md
      - Stories: epics-and-stories.md + historia-XXX/
  
  orchestrate_invocation:
    context:
      task: "Implementar conforme PRD + Architecture + Stories"
      required_agents: 4+
      suggested:
        - frontend-specialist
        - backend-specialist
        - database-architect
        - test-engineer
  
  output:
    - src/ (código)
    - tests/ (coverage 90%+)
    - verification: security_scan + lint + tests
```

---

## 📊 Comparison: /auto-bmad vs /bmad-from-prd

| Aspect | /auto-bmad | /bmad-from-prd |
|--------|------------|----------------|
| **Input** | Natural language prompt | Existing PRD.md |
| **Phases** | 6 (Phase 0-5) | 4 (Phase 0-3) |
| **Duration** | 20-60min | 15-40min |
| **Use Case** | Greenfield, zero docs | PRD exists |
| **PRD Creation** | ✅ Included | ❌ Skipped |

**Economia**: -25% a -33% de tempo

---

## 🧪 Example Usage

```bash
USER: /bmad-from-prd docs/01_Planejamento/ecommerce/PRD.md

[Phase 0: PRD Validation]
✅ PRD validado: 12 FRs, 4 personas, tech stack React+Node
GATE 0: "PRD correto?" → USER: "✅ Confirmed"

[Phase 1: Architecture]
@architect cria fase-3-architecture.md
GATE 1: "Aprovar architecture?" → USER: "✅ Sim"

[Phase 2: Stories]
@sm cria 15 stories (80 points)
GATE 2: "Aprovar stories?" → USER: "✅ Sim"

[Phase 3: Refinement]
USER escolhe: "Opção 2 - Amostra (3 stories)"
@po refina historia-001, historia-002, historia-003
GATE 3: "Iniciar implementation?" → USER: "✅ Sim"

[Phase 4: Implementation via /orchestrate]
@project-planner → PLAN.md
USER aprova PLAN.md
4 agents parallel → código gerado

[Complete: 35min total]
```

---

## ✅ Success Criteria

- [x] PRD lido e validado
- [x] Architecture criada
- [x] Stories refinadas (mínimo 2)
- [x] Código implementado
- [x] Testes 90%+
- [x] Gates aprovados

---

## 🔄 Error Handling

```yaml
error_scenarios:
  prd_not_found:
    action: "Arquivo não encontrado. Verificar path?"
    recovery: ask_user_for_correct_path
  
  prd_incomplete:
    detection:
      - missing_personas: true
      - missing_requirements: < 3
    action: |
      "PRD incompleto detectado:
      - Faltam personas
      - Poucos requirements (< 3)
      
      Opções:
      1. Completar PRD manualmente
      2. Usar /auto-bmad para gerar PRD completo"
  
  architecture_mismatch:
    detection: tech_stack_changed_mid_workflow
    action: notify_user + rollback_option
```

---

## 🎯 Integration Points

**Com PRD Manual**:
- Aceita qualquer formato (desde que tenha: personas, FRs, tech stack)
- Parser flexível

**Com /auto-bmad**:
- Pode retomar workflow /auto-bmad da Phase 2 se PRD foi gerado lá

**Com /orchestrate**:
- Phase 4 sempre delega para /orchestrate (comprovado)

---

**Workflow Criado Por**: @dev  
**Data**: 2026-02-05  
**Versão**: 1.0  
**Status**: ✅ Implementado - Sprint 2
