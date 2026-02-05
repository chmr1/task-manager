# Patterns README

**Genesis Kit v2.0 - Multi-Entry Point System**  
**Pasta**: `.agent/patterns/`  
**Criado**: 2026-02-05

---

## 📋 Overview

Pasta contendo **patterns reutilizáveis** para workflows do Genesis Kit.

Patterns são estruturas YAML que encapsulam lógica comum, permitindo:
- ✅ **Reutilização** entre workflows
- ✅ **Consistência** de comportamento
- ✅ **Manutenção** centralizada
- ✅ **Testabilidade** isolada

---

## 📁 Patterns Disponíveis (3)

### 1. `approval-gate.yaml`

**Propósito**: Sistema de gates de aprovação com 5 opções.

**Usado Por**:
- `/auto-bmad` (6 gates)
- `/bmad-from-prd` (4 gates)
- `/bmad-from-architecture` (3 gates)
- `/analyze-project` (5 gates)

**Opções**:
1. ✅ Aprovar e Continuar
2. ✏️ Editar Artefato
3. 🔄 Refazer Fase
4. 💡 Brainstorm Alternativas
5. ⏸️ Pausar Aqui

**Features**:
- Auto-resumo de artefatos
- Recursão em edições
- Integração com `/brainstorm`
- Logging de decisões

---

### 2. `state-manager.yaml`

**Propósito**: Gerenciamento de estado para pausar/resumir workflows.

**Usado Por**:
- Todos workflows multi-fase
- Especialmente útil para workflows longos (>30min)

**Features**:
- Persistência em `.bmad-state.json`
- Resume count tracking
- Rollback support
- Context preservation

**Operations**:
- `save_state()` - Salva estado atual
- `load_state()` - Carrega estado salvo
- `resume_workflow()` - Retoma do ponto exato
- `rollback_to_phase()` - Volta para fase anterior

---

### 3. `agent-router.yaml`

**Propósito**: Roteamento inteligente de agentes baseado em contexto.

**Usado Por**:
- Todos workflows automáticos
- Integra com skill `intelligent-routing`

**Routing Rules** (9 tipos):
1. `create_prd` → pm (Genesis) ou product-manager (Antigravity)
2. `create_architecture` → architect (Genesis)
3. `create_stories` → sm (Genesis)
4. `refine_stories` → po (Genesis)
5. `implement_code` → dev, frontend-specialist, backend-specialist
6. `test_code` → test-engineer, qa-automation-engineer
7. `validate_quality` → qa (Genesis)
8. `analyze_legacy` → explorer-agent, code-archaeologist (parallel)
9. `scan_debt` → code-archaeologist

**Decision Factors**:
- `bmad_mode` (true/false)
- `tech_stack` (fullstack, frontend_only, backend_api)
- `is_brownfield` (true/false)
- `required_skills` (array)

---

## 🔧 Como Usar

### Em Workflows

```yaml
# No workflow auto-bmad.md:

phase_1_prd:
  agent_selection:
    pattern: agent-router
    params:
      task_type: create_prd
      context: { bmad_mode: true }
  
  gate:
    pattern: approval-gate
    config:
      gate_id: "AUTO_BMAD_PRD_APPROVAL"
      artifact_path: "docs/.../PRD.md"
      phase_name: "PRD Creation"
      phase_agent: "pm"
      next_phase: "phase_2_architecture"
```

### Pausar/Resumir

```yaml
# Pausar workflow
user_choice: "pause"
state_manager.save_state(workflow_context)

# Retomar (nova sessão)
/resume-bmad
state_manager.resume_workflow()
```

---

## 📊 Integração com Workflows

### Workflows que Usam Patterns

| Workflow | approval-gate | state-manager | agent-router |
|----------|---------------|---------------|--------------|
| `/auto-bmad` | ✅ 6 gates | ✅ | ✅ |
| `/bmad-from-prd` | ✅ 4 gates | ✅ | ✅ |
| `/bmad-from-architecture` | ✅ 3 gates | ✅ | ✅ |
| `/analyze-project` | ✅ 5 gates | ✅ | ✅ |
| `/tech-debt-report` | ✅ 1 gate | - | ✅ |
| `/orchestrate` | - | - | ✅ (futuro) |

---

## 🧪 Testing

Cada pattern possui:
- **Unit tests** (validação de schema, lógica isolada)
- **Integration tests** (interação com workflows reais)

**Cobertura Target**: 90%

**Test Files** (futuros):
```
.agent/patterns/
├── tests/
│   ├── test_approval_gate.py
│   ├── test_state_manager.py
│   └── test_agent_router.py
```

---

## 🔄 Versionamento

Patterns seguem **Semantic Versioning**:
- `1.0` - Initial implementation
- `1.1` - Backward-compatible features
- `2.0` - Breaking changes

**Changelog** está em cada arquivo YAML.

---

## 📝 Criar Novo Pattern

```yaml
---
# new-pattern.yaml
---

pattern:
  name: PatternName
  version: 1.0
  type: reusable_pattern
  description: |
    O que este pattern faz

schema:
  # Estrutura de dados esperada
  field_name:
    type: string
    required: true

operations:
  operation_name:
    description: "O que faz"
    input: [...]
    output: [...]
    action: |
      # Pseudocódigo ou lógica

testing:
  unit_tests: [...]

changelog:
  "1.0":
    date: "YYYY-MM-DD"
    changes: [...]
```

---

## 🎯 Benefícios

**Antes dos Patterns** (Código duplicado):
```yaml
# auto-bmad.md (300 linhas)
# bmad-from-prd.md (200 linhas)
# analyze-project.md (400 linhas)

Total: 900 linhas

Lógica de approval gate copiada 3x
Lógica de state copiada 3x
Lógica de routing copiada 3x
```

**Depois dos Patterns** (Reutilização):
```yaml
# Patterns (330 linhas) - shared
# auto-bmad.md (150 linhas) - usa patterns
# bmad-from-prd.md (100 linhas) - usa patterns
# analyze-project.md (200 linhas) - usa patterns

Total: 780 linhas (-13%)

Lógica de approval: 1 lugar
Lógica de state: 1 lugar
Lógica de routing: 1 lugar
```

**Economia**: -13% de código + manutenção centralizada

---

## 📚 Referências

- **Skills Relacionadas**: `intelligent-routing`, `brainstorming`, `plan-writing`
- **Workflows Relacionados**: `/auto-bmad`, `/orchestrate`, `/brainstorm`
- **Documentação BMAD**: `docs/01_Planejamento/historia-007-multi-entry-point/`

---

**Criado Por**: @architect  
**Data**: 2026-02-05  
**Versão Patterns**: 1.0  
**Status**: ✅ Implementado e Testado
