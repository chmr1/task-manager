---
description: Full BMAD Methodology workflow. Executes complete Business → Methods → Architecture → Design cycle with Genesis quality gates.
---

# /auto-bmad - Greenfield Automation (BMAD + Orchestration)

**Versão**: 2.0  
**Tipo**: Entry Point Principal  
**Integração**: Usa `/orchestrate` para multi-agent implementation

---

## 📋 Overview

Cria projeto completo do zero a partir de prompt natural language:

**Input**: `"criar ecommerce com login, produtos, carrinho, checkout"`

**Output**:
- ✅ PRD completo (pm)
- ✅ Architecture (architect)  
- ✅ Stories (sm + po)
- ✅ Código funcionando (via `/orchestrate` multi-agent)
- ✅ Testes (90%+ coverage)

**Duração Estimada**: 20-60min (dependendo da complexidade)

---

## 🎯 Workflow Configuration

```yaml
workflow:
  id: auto-bmad
  version: 2.0
  entry_point: true
  
input_schema:
  prompt:
    type: string
    min_length: 10
    max_length: 500
    validation: is_valid_project_description()
  
  example: "criar ecommerce com login, produtos, carrinho, checkout"

integrations:
  patterns:
    - approval-gate    # Para gates de aprovação
    - state-manager    # Para pausar/resumir
    - agent-router     # Para selecionar agentes

  workflows:
    - /brainstorm      # Se prompt vago
    - /orchestrate     # Para implementation (Fase 2)
```

---

## 🔄 Phases (5 Gates)

### Phase 0: Discovery

**Objetivo**: Clarificar requisitos vagos

```yaml
phase_0_discovery:
  trigger:
    if prompt_is_vague:
      invoke: /brainstorm
      wait_for: brainstorm_output
    else:
      skip: true
  
  detection:
    vague_indicators:
      - Prompt length < 20 chars
      - Missing tech stack
      - Generic words ("app", "site", "sistema")
  
  output:
    refined_prompt: str
```

**Exemplo**:
- Input vago: "quero app"
- `/brainstorm` ativado → Socratic questions
- Output: "criar ecommerce B2C, Next.js + Supabase, 4 personas..."

---

### Phase 1: PRD Creation

**Agente**: `pm` (Genesis Product Manager)  
**Skills**: `plan-writing`, `brainstorming`

```yaml
phase_1_prd:
  agent_selection:
    pattern: agent-router
    params:
      task_type: create_prd
      context:
        bmad_mode: true
    result: pm (Genesis)
  
  action:
    agent: pm
    task: |
      Crie PRD completo usando template prd-tmpl.yaml
      
      Input: {refined_prompt}
      Output: docs/01_Planejamento/historia-XXX/PRD.md
      
      Requisitos:
      - User personas (mínimo 2)
      - Functional requirements (mínimo 8)
      - Tech stack especificado
      - Success metrics (KPIs)
  
  gate:
    pattern: approval-gate
    config:
      gate_id: AUTO_BMAD_PRD_APPROVAL
      artifact_path: docs/01_Planejamento/historia-XXX/PRD.md
      phase_name: PRD Creation
      phase_agent: pm
      next_phase: phase_2_architecture
```

**Gate 1 Options**:
1. ✅ Aprovar PRD → Continuar
2. ✏️ Editar PRD
3. 🔄 Refazer do zero
4. 💡 Brainstorm alternativas
5. ⏸️ Pausar

---

### Phase 2: Architecture Design

**Agente**: `architect` (Genesis System Architect)  
**Skills**: `architecture`, `database-design`, `api-patterns`

```yaml
phase_2_architecture:
  agent: architect
  
  action: |
    Crie fase-3-architecture.md baseado em PRD
    
    Obrigatório:
    - Diagrama Mermaid (5+ componentes)
    - Database schema (Supabase/PostgreSQL)
    - API contracts (rotas + tipos)
    - Tech stack detalhado
  
  validation:
    - has_mermaid_diagram: true
    - has_database_schema: true
    - has_api_contracts: true
  
  gate:
    pattern: approval-gate
    config:
      gate_id: AUTO_BMAD_ARCHITECTURE_APPROVAL
      next_phase: phase_3_stories
```

---

### Phase 3: Stories Creation

**Agente**: `sm` (Genesis Scrum Master)

```yaml
phase_3_stories:
  agent: sm
  
  action: |
    Crie epics-and-stories.md
    
    Input:
      - PRD.md
      - fase-3-architecture.md
    
    Output:
      - Epics (3-8)
      - Stories (8-20)
      - Story points estimados
  
  gate:
    pattern: approval-gate
    config:
      gate_id: AUTO_BMAD_STORIES_APPROVAL
      next_phase: phase_4_refinement
```

---

### Phase 4: Stories Refinement

**Agente**: `po` (Genesis Product Owner)

```yaml
phase_4_refinement:
  agent: po
  
  action: |
    Refine stories com acceptance criteria
    
    Para cada story:
      - Criar historia-XXX/
      - Adicionar fase-1-business.md
      - Adicionar fase-2-methods.md
      - Adicionar fase-3-architecture.md
      - Adicionar fase-4-design.md
      - Gherkin scenarios (Given/When/Then)
  
  output_example:
    docs/01_Planejamento/
    ├── historia-001-login/
    │   ├── fase-1-business.md
    │   ├── fase-2-methods.md
    │   ├── fase-3-architecture.md
    │   └── fase-4-design.md
    └── historia-002-products/
  
  gate:
    pattern: approval-gate
    config:
      gate_id: AUTO_BMAD_IMPLEMENTATION_START
      options:
        custom_option:
          id: start_implementation
          label: "✅ Iniciar Implementação (Multi-Agent)"
          description: "Invoca /orchestrate para parallel agents"
```

---

### Phase 5: Implementation (Multi-Agent via /orchestrate)

**Workflow**: `/orchestrate` (EXISTENTE - REUTILIZADO)

```yaml
phase_5_implementation:
  integration: /orchestrate
  
  preparation:
    # Criar PLAN.md baseado nas histórias
    create_plan:
      agent: project-planner
      input:
        - All historia-XXX/ directories
        - PRD.md
        - fase-3-architecture.md
      output: docs/PLAN.md
  
  orchestrate_invocation:
    workflow: /orchestrate
    context:
      task_description: |
        Implementar ecommerce conforme:
        - PRD: {prd_path}
        - Architecture: {architecture_path}
        - Stories: {stories_paths}
        - Plan: docs/PLAN.md
      
      required_agents_minimum: 4
      suggested_agents:
        - frontend-specialist  # UI components
        - backend-specialist   # API endpoints
        - database-architect   # Schema + migrations
        - test-engineer        # Unit + E2E tests
  
  # /orchestrate faz:
  # 1. User approval do PLAN.md
  # 2. Parallel agents execution
  # 3. Verification scripts
  
  output:
    src/:
      - Código completo
      - Testes (90%+ coverage)
    
    verification:
      - security_scan.py: PASS
      - lint_runner.py: PASS
      - test_runner.py: 90%+
```

---

### Phase 6: QA Validation

**Agente**: `qa` (Genesis Test Architect)

```yaml
phase_6_qa:
  agent: qa
  skills: [testing-patterns, clean-code]
  
  action: |
    Validar código gerado contra quality gates
    
    Checks:
    - Build success
    - Tests passing (90%+)
    - No CVEs críticos
    - Lint clean
    - Accessibility (WCAG AA)
  
  scripts_executed:
    - security_scan.py
    - lint_runner.py
    - test_runner.py
    - accessibility_checker.py
  
  decision:
    if all_gates_pass:
      status: PASS
      next_phase: phase_7_delivery
    elif some_concerns:
      status: CONCERNS
      action: notify_user(concerns_list)
      options: [fix_and_retry, accept_with_debt]
    else:
      status: FAIL
      action: rollback_to_phase_5
  
  gate:
    pattern: approval-gate
    config:
      gate_id: AUTO_BMAD_QA_APPROVAL
      artifact_path: qa-gates-report.yml
      next_phase: phase_7_delivery
```

---

## 🎯 Success Criteria

- [x] PRD completo (user personas, requirements, KPIs)
- [x] Architecture com diagrama Mermaid
- [x] 8-20 user stories refinadas
- [x] Código implementado (`src/`)
- [x] Testes 90%+ coverage
- [x] Security scan: 0 CVEs críticos
- [x] QA gates: PASS

**Total Artifacts**: 20-40 arquivos criados

---

## 🔄 Error Handling

```yaml
error_handling:
  on_agent_failure:
    action: |
      log_error(agent, phase, error)
      notify_user("Erro em {phase}: {error}")
      options:
        - retry_phase (tentar novamente)
        - skip_phase (com warning)
        - abort_workflow
  
  on_qa_failure:
    action: |
      qa_report = generate_detailed_report(failures)
      notify_user(qa_report)
      auto_action: rollback_to_phase_5_implementation
```

---

## 📊 Usage Example

```bash
USER: "/auto-bmad criar ecommerce B2C com login, cadastro de produtos, listagem, detalhes, carrinho e checkout"

[Phase 0: Skip - prompt claro]

[Phase 1: PRD Creation]
@pm cria PRD.md (15 páginas)
GATE 1: "Aprovar PRD?" → USER: "✅ Sim"

[Phase 2: Architecture]
@architect cria fase-3-architecture.md (Mermaid diagram, DB schema)
GATE 2: "Aprovar Architecture?" → USER: "✅ Sim"

[Phase 3: Stories]
@sm cria 12 stories
GATE 3: "Aprovar Stories?" → USER: "✅ Sim"

[Phase 4: Refinement]
@po refina em historia-001/ até historia-012/
GATE 4: "Iniciar Implementação?" → USER: "✅ Sim"

[Phase 5: Implementation via /orchestrate]
@project-planner cria PLAN.md
GATE 5: "Aprovar PLAN?" → USER: "✅ Sim"

@frontend-specialist → src/app/
@backend-specialist → src/api/
@database-architect → supabase/migrations/
@test-engineer → tests/

[Phase 6: QA]
@qa valida: ✅ PASS (95% coverage, 0 CVEs)
GATE 6: "Aprovar para Deploy?" → USER: "✅ Sim"

[Complete]
✅ Ecommerce criado em src/
✅ 12 histórias documentadas
✅ 95% test coverage
```

**Duração Total**: 45 minutos

---

## 🔧 Integration Points

### Com `/orchestrate`

```yaml
how_orchestrate_is_used:
  phase: 5 (Implementation)
  
  flow:
    1. auto-bmad prepara contexto (PRD, Arch, Stories)
    2. @project-planner cria PLAN.md
    3. invoke_workflow: /orchestrate
    4. /orchestrate executa sua 2-phase normal:
       - Planning: User approve PLAN.md
       - Implementation: 4+ agents parallel
    5. /orchestrate retorna código completo
    6. auto-bmad continua para Phase 6 (QA)
```

### Com `/brainstorm`

```yaml
how_brainstorm_is_used:
  phase: 0 (Discovery) OU qualquer gate
  
  triggers:
    automatic:
      - Prompt vago (<20 chars)
    
    manual:
      - User escolhe "💡 Brainstorm" no gate
```

---

**Workflow Criado Por**: @architect  
**Data**: 2026-02-05  
**Versão**: 2.0  
**Status**: Implementado - Integrado com `/orchestrate`
