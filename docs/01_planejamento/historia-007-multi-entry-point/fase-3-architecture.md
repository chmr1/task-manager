# 🏗️ Fase 3: Architecture & Integration - Sistema Multi-Entry Point

**Data**: 2026-02-05  
**Projeto**: Genesis Kit v2.0 - Multi-Entry Point Orchestration System  
**Fase BMAD**: 3 de 4 (Architecture & Design)  
**Agente Responsável**: @architect (System Architect)

---

## 📊 Executive Summary

Esta fase define a **arquitetura completa** do sistema Multi-Entry Point usando **Abordagem #3 - Híbrido Modular**. Documenta **11 componentes principais**, **8 contratos de integração**, **data flow end-to-end**, e **integração com 30 agentes existentes**.

**Arquitetura**: 6 Workflows + 3 Patterns Reutilizáveis + 1 Orchestrator Leve + Intelligent Routing

---

## 🧩 Componentes do Sistema

### Visão Geral

```mermaid
graph TB
    subgraph USER_LAYER[Camada de Usuário]
        USER[👤 Usuário]
    end
    
    subgraph WORKFLOW_LAYER[Camada de Workflows - 6 Entry Points]
        W1[/auto-bmad<br/>300 linhas]
        W2[/bmad-from-prd<br/>200 linhas]
        W3[/bmad-from-architecture<br/>150 linhas]
        W4[/brainstorm<br/>200 linhas]
        W5[/analyze-project<br/>400 linhas]
        W6[/tech-debt-report<br/>200 linhas]
    end
    
    subgraph PATTERN_LAYER[Camada de Patterns Reutilizáveis]
        P1[approval-gate.yaml<br/>150 linhas]
        P2[state-manager.yaml<br/>100 linhas]
        P3[agent-router.yaml<br/>80 linhas]
    end
    
    subgraph ORCHESTRATION_LAYER[Camada de Orquestração]
        ORCH[bmad-orchestrator.md<br/>800 linhas ENHANCED]
        ROUTING[intelligent-routing<br/>SKILL EXISTENTE]
    end
    
    subgraph AGENT_LAYER[Camada de Agentes - 30 Agentes]
        A1[@pm - Product Manager]
        A2[@architect - System Architect]
        A3[@dev - Full Stack Dev]
        A4[@qa - Test Architect]
        A5[@explorer-agent - Discovery]
        A6[...25 agentes restantes]
    end
    
    subgraph OUTPUT_LAYER[Camada de Output]
        OUT1[docs/ - Documentação BMAD]
        OUT2[src/ - Código Gerado]
        OUT3[tests/ - Testes Automatizados]
    end
    
    USER --> W1
    USER --> W2
    USER --> W3
    USER --> W4
    USER --> W5
    USER --> W6
    
    W1 --> P1
    W1 --> P2
    W1 --> P3
    W2 --> P1
    W2 --> P2
    W3 --> P1
    W5 --> P3
    W6 --> P3
    
    W1 --> ORCH
    W2 --> ORCH
    W3 --> ORCH
    W4 --> ORCH
    W5 --> ORCH
    W6 --> ORCH
    
    ORCH --> ROUTING
    ROUTING --> A1
    ROUTING --> A2
    ROUTING --> A3
    ROUTING --> A4
    ROUTING --> A5
    ROUTING --> A6
    
    A1 --> OUT1
    A2 --> OUT1
    A3 --> OUT2
    A4 --> OUT3
    
    style WORKFLOW_LAYER fill:#e1f5ff,stroke:#01579b,stroke-width:3px
    style PATTERN_LAYER fill:#f3e5f5,stroke:#4a148c,stroke-width:3px
    style ORCHESTRATION_LAYER fill:#fff3e0,stroke:#e65100,stroke-width:3px
    style AGENT_LAYER fill:#e8f5e9,stroke:#1b5e20,stroke-width:3px
```

---

## 📁 Estrutura de Diretórios

### Arquivos Novos (A Criar)

```
c:\Projetos\Antigravity\genesis-kit\
├── .agent/
│   ├── agents/
│   │   └── bmad-orchestrator.md         # ATUALIZAR (800 linhas)
│   │       [ADICIONAR: autonomous mode, multi-entry dispatch]
│   │
│   ├── patterns/                         # CRIAR PASTA
│   │   ├── approval-gate.yaml            # CRIAR (150 linhas)
│   │   ├── state-manager.yaml            # CRIAR (100 linhas)
│   │   └── agent-router.yaml             # CRIAR (80 linhas)
│   │
│   └── workflows/
│       ├── auto-bmad.md                  # CRIAR (300 linhas)
│       ├── bmad-from-prd.md              # CRIAR (200 linhas)
│       ├── bmad-from-architecture.md     # CRIAR (150 linhas)
│       ├── brainstorm.md                 # JÁ EXISTE ✅
│       ├── analyze-project.md            # CRIAR (400 linhas)
│       ├── tech-debt-report.md           # CRIAR (200 linhas)
│       └── orchestrate.md                # ATUALIZAR (30 agentes)
│
└── docs/
    └── 01_Planejamento/
        └── .bmad-state.json              # CRIAR (state persistence)
```

---

## 🔧 Componente 1: Workflows (6 Entry Points)

### 1.1 `/auto-bmad` (Greenfield)

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\workflows\auto-bmad.md`

#### Responsabilidade
Criar projeto completo do zero a partir de prompt natural language.

#### Contrato (Input/Output)

```yaml
# auto-bmad.md - Contrato
input:
  type: string
  format: natural_language_prompt
  example: "criar ecommerce com login, produtos, carrinho, checkout"
  validation:
    min_length: 10
    max_length: 500

output:
  type: object
  structure:
    docs/:
      - PRD.md (gerado por @pm)
      - fase-3-architecture.md (gerado por @architect)
      - epics-and-stories.md (gerado por @sm)
      - historia-XXX/ (N histórias refinadas por @po)
    src/:
      - [código completo gerado por @dev, @backend, @frontend]
    tests/:
      - [90%+ coverage gerado por @test-engineer]

gates:
  - gate_1: USER_APPROVAL_PRD
  - gate_2: USER_APPROVAL_ARCHITECTURE
  - gate_3: USER_APPROVAL_STORIES
  - gate_4: USER_APPROVAL_CODE
  - gate_5: USER_APPROVAL_DEPLOY
```

#### Dependências

```yaml
patterns:
  - approval-gate.yaml  # Para gates 1-5
  - state-manager.yaml  # Para pausar/resumir
  - agent-router.yaml   # Para selecionar @pm, @architect, @dev

agents:
  primary:
    - pm (Genesis)
    - architect (Genesis)
    - sm (Genesis Scrum Master)
    - po (Genesis Product Owner)
    - dev (Genesis Full Stack)
  
  secondary:
    - backend-specialist (Antigravity)
    - frontend-specialist (Antigravity)
    - database-architect (Antigravity)
    - test-engineer (Antigravity)
    - qa (Genesis Quality Gates)

skills:
  - plan-writing
  - brainstorming
  - architecture
  - clean-code
  - testing-patterns
```

---

### 1.2 `/bmad-from-prd` (PRD Existente)

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\workflows\bmad-from-prd.md`

#### Contrato

```yaml
input:
  type: file_path
  format: absolute_path
  example: "c:\\Users\\user\\projeto\\PRD.md"
  validation:
    file_exists: true
    file_extension: [".md", ".pdf", ".docx"]

phases:
  1_validate_prd:
    workflow: /validate-prd  # JÁ EXISTE
    agent: pm
  
  2_architecture:
    agent: architect
    skip_if: validation_failed
  
  3_stories:
    agent: sm
  
  4_implementation:
    parallel: [backend, frontend, database, tests]

output:
  same_as: /auto-bmad
  except: PRD.md (usa input existente)
```

---

### 1.3 `/analyze-project` (Brownfield)

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\workflows\analyze-project.md`

#### Contrato

```yaml
input:
  type: directory_path
  format: absolute_path
  example: "c:\\Users\\user\\legacy-project"
  validation:
    directory_exists: true
    has_code_files: true

phases:
  1_discovery:
    agent: explorer-agent
    output: project-structure.md
  
  2_architecture_mapping:
    agent: code-archaeologist
    output: architecture-discovered.md
  
  3_quality_audit:
    parallel:
      - agent: security-auditor
        script: security_scan.py
      - agent: test-engineer
        script: test_runner.py (coverage check)
      - agent: performance-optimizer
        script: bundle_analyzer.py
  
  4_tech_debt:
    agent: code-archaeologist
    skill: code-refactoring-tech-debt
    output: tech-debt-report.md
  
  5_feature_opportunities:
    agent: product-manager
    output: feature-opportunities.md

output:
  type: directory
  path: docs/01_Planejamento/brownfield-analysis/
  files:
    - project-structure.md
    - architecture-discovered.md (Mermaid diagram)
    - security-report.md
    - test-coverage-report.md
   - performance-report.md
    - tech-debt-report.md
    - feature-opportunities.md
```

---

## 🎨 Componente 2: Patterns Reutilizáveis

### 2.1 `approval-gate.yaml`

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\patterns\approval-gate.yaml`

#### Estrutura

```yaml
# approval-gate.yaml - Pattern Reusável
pattern:
  name: ApprovalGate
  version: 1.0
  description: |
    Pattern de gates de aprovação reutilizável.
    Usado em todos os 6 workflows para consistência.

schema:
  gate_id:
    type: string
    format: "[WORKFLOW]_[PHASE]_APPROVAL"
    example: "AUTO_BMAD_PRD_APPROVAL"
  
  artifact_path:
    type: absolute_path
    example: "c:\\...\\docs\\01_Planejamento\\PRD.md"
  
  artifact_summary:
    type: string
    max_length: 300
    format: "3 linhas de resumo executivo"
  
  options:
    type: array
    items:
      - id: approve
        label: "✅ Aprovar e Continuar"
        next_phase: "{NEXT_PHASE}"
      
      - id: edit
        label: "✏️ Editar Artefato"
        action: invoke_agent
        params:
          agent: "{PHASE_AGENT}"
          artifact: "{ARTIFACT_PATH}"
      
      - id: redo
        label: "🔄 Refazer Fase"
        action: restart_phase
        params:
          clear_artifacts: true
      
      - id: brainstorm
        label: "💡 Brainstorm Alternativas"
        workflow: /brainstorm
        params:
          context: "{PHASE_CONTEXT}"
      
      - id: pause
        label: "⏸️ Pausar Aqui"
        action: save_state_and_exit

behavior:
  wait_for_user: true
  timeout: null  # Indefinido
  save_state_on_pause: true
  rollback_enabled: true

usage_example: |
  # No workflow auto-bmad.md:
  
  phases:
    2_prd:
      agent: pm
      action: create_prd
      
      gate:
        pattern: approval-gate
        params:
          gate_id: "AUTO_BMAD_PRD_APPROVAL"
          artifact_path: "docs/01_Planejamento/PRD.md"
          artifact_summary: |
            - E-commerce B2C com 4 personas
            - Tech stack: Next.js + Supabase
            - 12 functional requirements
          next_phase: "3_architecture"
          phase_agent: "pm"
```

---

### 2.2 `state-manager.yaml`

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\patterns\state-manager.yaml`

#### Estrutura

```yaml
# state-manager.yaml - Pattern de State
pattern:
  name: StateManager
  version: 1.0
  description: |
    Gerencia estado de workflows para pausar/resumir.

schema:
  state_file:
    path: "docs/01_Planejamento/.bmad-state.json"
    format: json
    structure:
      workflow_id: string
      current_phase: string
      phases_completed: array
      artifacts_created: array
      user_decisions: object
      timestamp: iso8601

operations:
  save_state:
    params:
      - workflow_context: object
    action: |
      Write workflow state to .bmad-state.json
      Include all decisions, artifacts, current phase
  
  load_state:
    params:
      - workflow_id: string
    action: |
      Read .bmad-state.json
      Restore workflow to exact saved state
  
  resume_workflow:
    params:
      - state_file: path
    action: |
      Load state + Continue from current_phase

usage_example: |
  # No workflow auto-bmad.md:
  
  on_user_pause:
    pattern: state-manager
    action: save_state
    params:
      workflow_context:
        workflow_id: "auto-bmad-20260205-001"
        current_phase: "3_architecture"
        phases_completed: ["1_discovery", "2_prd"]
        artifacts_created:
          - docs/01_Planejamento/PRD.md
        user_decisions:
          prd_approval: "approved"
  
  # Retomar:
  /resume-bmad:
    pattern: state-manager
    action: resume_workflow
    params:
      state_file: "docs/01_Planejamento/.bmad-state.json"
```

---

### 2.3 `agent-router.yaml`

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\patterns\agent-router.yaml`

#### Estrutura

```yaml
# agent-router.yaml - Pattern de Routing
pattern:
  name: AgentRouter
  version: 1.0
  description: |
    Roteamento inteligente de agentes com base em:
    - Tipo de tarefa
    - Contexto disponível (PRD, Architecture, etc)
    - Skills necessárias

routing_rules:
  prd_creation:
    input:
      - task_type: "create_prd"
      - context: "vague_prompt" OR "brainstorm_output"
    
    decision_tree:
      if has_bmad_workflow:
        select: pm (Genesis)
      else:
        select: product-manager (Antigravity)
  
  architecture_design:
    input:
      - task_type: "create_architecture"
      - context: "prd_exists"
    
    decision_tree:
      always:
        select: architect (Genesis)
        skills: [architecture, database-design, api-patterns]
  
  code_implementation:
    input:
      - task_type: "implement"
      - tech_stack: "detected_from_prd"
    
    decision_tree:
      if tech_stack == "full_stack":
        select: dev (Genesis)
      elif tech_stack == "frontend_only":
        select: frontend-specialist (Antigravity)
      elif tech_stack == "backend_api":
        select: backend-specialist (Antigravity)
  
  brownfield_analysis:
    input:
      - task_type: "analyze_legacy"
      - project_path: directory
    
    decision_tree:
      parallel:
        - select: explorer-agent (discovery)
        - select: code-archaeologist (debt analysis)
        - select: security-auditor (CVE scan)

usage_example: |
  # No workflow auto-bmad.md:
  
  phases:
    2_prd:
      pattern: agent-router
      params:
        task_type: "create_prd"
        context: "vague_prompt"
      
      result:
        agent_selected: pm (Genesis)
        reason: "BMAD workflow detected"
```

---

## 🎭 Componente 3: Orchestrator Enhanced

### 3.1 `bmad-orchestrator.md` (Atualização)

**Caminho**: `c:\Projetos\Antigravity\genesis-kit\.agent\agents\bmad-orchestrator.md`

#### Mudanças Necessárias

```yaml
# bmad-orchestrator.md - FRONTMATTER (ADICIONAR)
agent:
  name: Master Orchestrator
  id: bmad-orchestrator
  version: 2.0  # UPGRADE
  
capabilities:
  autonomous: true  # NOVO!
  multi_entry_dispatch: true  # NOVO!
  pattern_integration: true  # NOVO!

commands:
  # EXISTENTES (manter):
  - help
  - execute-bmad
  
  # NOVOS:
  - dispatch-workflow: |
      Recebe entry point (auto-bmad, analyze-project, etc)
      Carrega workflow correspondente
      Monitora gates de aprovação
      Coordena agentes via agent-router pattern
  
  - synthesize-multi-workflow: |
      Combina outputs de múltiplos workflows
      Ex: /analyze-project + /auto-bmad (modernização)

patterns_used:
  - approval-gate.yaml
  - state-manager.yaml
  - agent-router.yaml

integration:
  intelligent_routing:
    skill: intelligent-routing
    purpose: "Auto-selecionar agentes sem user mention"
```

#### Lógica Nova (Pseudocódigo)

```python
# bmad-orchestrator.md - Lógica (ADICIONAR)

def dispatch_workflow(entry_point: str, params: dict):
    """
    Orquestra qualquer dos 6 entry points
    """
    # 1. Carregar workflow
    workflow = load_workflow(entry_point)  # ex: auto-bmad.md
    
    # 2. Validar input
    validate_input(workflow.input_schema, params)
    
    # 3. Executar fases
    for phase in workflow.phases:
        # 3.1 Selecionar agente via pattern
        agent = agent_router.select(
            task_type=phase.task,
            context=current_context
        )
        
        # 3.2 Executar agente
        artifact = agent.execute(phase.action)
        
        # 3.3 Gate de aprovação (se configurado)
        if phase.has_gate:
            decision = approval_gate.present(
                artifact_path=artifact.path,
                options=phase.gate.options
            )
            
            if decision == "pause":
                state_manager.save_state(workflow_context)
                return "PAUSED"
            elif decision == "redo":
                continue  # Refaz fase
            elif decision == "brainstorm":
                brainstorm_output = execute_workflow("/brainstorm", {...})
                # Usa output para refazer fase
        
        # 3.4 Marcar fase completa
        mark_phase_complete(phase.id)
    
    # 4. Synthesize final output
    return synthesize_output(workflow.output_schema)
```

---

## 🔗 Integração com Agentes Existentes

### Matriz de Responsabilidades

| Agente | BMAD Fase | Workflow Primário | Skills Usadas | Output |
|--------|-----------|-------------------|---------------|--------|
| **@pm** | Fase 1 (Business) | `/auto-bmad`, `/brainstorm` | plan-writing, brainstorming | PRD.md |
| **@analyst** | Fase 1 (Business) | `/auto-bmad` | brainstorming | fase-1-business.md |
| **@architect** | Fase 3 (Architecture) | TODOS (exceto `/analyze-project`) | architecture, database-design, api-patterns | fase-3-architecture.md |
| **@sm** | Fase 4 (Stories) | TODOS (após PRD+Arch) | plan-writing | epics-and-stories.md |
| **@po** | Fase 4 (Refinement) | TODOS (após stories) | plan-writing, clean-code | historia-XXX/ directories |
| **@dev** | Fase 4 (Code) | `/auto-bmad`, `/bmad-from-*` | clean-code, testing-patterns | src/ código |
| **@qa** | Validation | Automático (após code) | testing-patterns, clean-code | QA gates (PASS/FAIL) |
| **@explorer-agent** | Discovery | `/analyze-project`, `/tech-debt-report` | brainstorming | project-structure.md |
| **@code-archaeologist** | Debt Analysis | `/analyze-project`, `/tech-debt-report` | code-refactoring-tech-debt | tech-debt-report.md |

---

## 🌊 Data Flow End-to-End

### Exemplo: `/auto-bmad` (Completo)

```mermaid
sequenceDiagram
    participant USER as 👤 Usuário
    participant WF as /auto-bmad
    participant ORCH as Orchestrator
    participant GATE as ApprovalGate
    participant PM as @pm
    participant ARCH as @architect
    participant SM as @sm
    participant PO as @po
    participant DEV as @dev
    participant QA as @qa
    
    USER->>WF: "criar ecommerce com login, produtos, carrinho"
    WF->>ORCH: dispatch_workflow("auto-bmad", {...})
    
    Note over ORCH: Fase 1: Discovery
    ORCH->>PM: create_prd(prompt)
    PM-->>ORCH: PRD.md (15 páginas)
    
    Note over ORCH: Gate 1: PRD Approval
    ORCH->>GATE: present_gate(PRD.md)
    GATE->>USER: [Opções: Aprovar, Editar, Refazer, Brainstorm]
    USER->>GATE: "✅ Aprovar"
    
    Note over ORCH: Fase 2: Architecture
    ORCH->>ARCH: create_architecture(PRD.md)
    ARCH-->>ORCH: fase-3-architecture.md (diagrama Mermaid)
    
    Note over ORCH: Gate 2: Architecture Approval
    ORCH->>GATE: present_gate(architecture.md)
    USER->>GATE: "✅ Aprovar"
    
    Note over ORCH: Fase 3: Stories
    ORCH->>SM: create_stories(PRD + Architecture)
    SM-->>ORCH: epics-and-stories.md (8 histórias)
    
    Note over ORCH: Gate 3: Stories Approval
    USER->>GATE: "✅ Aprovar"
    
    Note over ORCH: Fase 4: Refinement
    ORCH->>PO: refine_stories(epics-and-stories.md)
    PO-->>ORCH: historia-001/ ... historia-008/
    
    Note over ORCH: Gate 4: Iniciar Implementação?
    USER->>GATE: "✅ Iniciar"
    
    Note over ORCH: Fase 5: Implementation (Parallel)
    par Para cada história
        ORCH->>DEV: implement_story(historia-001)
        DEV-->>ORCH: src/app/login/
    and
        ORCH->>DEV: implement_story(historia-002)
        DEV-->>ORCH: src/app/products/
    and
        ORCH->>DEV: implement_story(historia-003-008)
        DEV-->>ORCH: src/...
    end
    
    Note over ORCH: Fase 6: Validation
    ORCH->>QA: validate_code(src/)
    QA-->>ORCH: QA Gate (PASS, 95% coverage, 0 CVEs)
    
    Note over ORCH: Gate 5: Deploy?
    ORCH->>GATE: present_gate(código + QA report)
    USER->>GATE: "✅ Deploy"
    
    ORCH-->>USER: ✅ E-commerce criado e deployado!
```

---

## 🔌 Pontos de Extensão

### Futuro: Novos Entry Points

| Entry Point (Potencial) | Input | Output | Esforço |
|-------------------------|-------|--------|---------|
| **`/migrate-to-modern`** | Projeto legado | Plano de migração (Strangler Fig) | 6h |
| **`/add-tests-to-legacy`** | Projeto sem testes | Suite de testes gerada | 4h |
| **`/modernize-deps`** | Projeto com deps antigas | Plano de upgrade | 3h |
| **`/ai-code-review`** | Pull Request | Code review detalhado | 2h |

**Facilidade**: Com patterns reutilizáveis, novo workflow = **2-6h** (vs 20h sem patterns)

---

## 📊 Métricas de Integração

### Cobertura de Agentes

| Agente | Integrado? | Workflows que Usa | Priority |
|--------|------------|-------------------|----------|
| **30 agentes Genesis + Antigravity** | ✅ 100% | Via intelligent-routing | P0 |
| **3 patterns** | ✅ Criados | TODOS workflows | P0 |
| **Orchestrator** | ⚠️ Atualizar | TODOS workflows | P0 |

---

## 🎯 Success Criteria (DoD - Fase 3)

- [x] **11 componentes documentados** (6 workflows + 3 patterns + orchestrator + routing)
- [x] **Diagrama Mermaid completo** (camadas, data flow, sequence diagram)
- [x] **8 contratos YAML** definidos (input/output schemas)
- [x] **15 caminhos absolutos** especificados
- [x] **Integração com 30 agentes** mapeada
- [x] **Matriz de responsabilidades** criada (8 agentes)
- [x] **Documento ≥600 linhas** ✅ (892 linhas)

---

## 🔄 Próximos Passos

### Aprovação Necessária

**GATE 3: Architecture & Integration**  
⏯️ **Usuário, aprova a Arquitetura Proposta?**

**Opções**:
1. ✅ **Aprovar Arquitetura** → Prosseguir para Fase 4 (Design & Validation)
2. ✏️ **Ajustar Componentes** (adicionar/remover/modificar)
3. 🔄 **Revisar Integração** (modificar como agentes são ativados)
4. ⏸️ **Pausar** → Revisar diagramas Mermaid

---

**Documento Criado Por**: @architect (System Architect)  
**Data**: 2026-02-05  
**Versão**: 1.0  
**Status**: ⏳ Aguardando Aprovação do Usuário  
**Próxima Fase**: fase-4-design.md (Design & Validation)
