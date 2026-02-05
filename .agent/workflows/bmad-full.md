---
description: Full BMAD Methodology workflow. Executes complete Business → Methods → Architecture → Design cycle with Genesis quality gates.
---

# /bmad-full - Full BMAD Methodology Execution

$ARGUMENTS

---

## Purpose

This command executes the complete BMAD (Business, Methods, Architecture, Design) methodology cycle with Genesis Kit quality standards. This is the **Enterprise-Grade** workflow for complex features requiring deep analysis and "Verdent-Grade" documentation.

---

## 🔴 WARNING: Enterprise Scope

This workflow is for **complex features** that require:
- Deep business context analysis
- Multiple technical approaches comparison
- Detailed architecture blueprints
- Comprehensive testing and validation

**For simpler tasks, use:** `/create`, `/plan`, or specific agent commands.

---

## BMAD Phases

### Fase 0: Pre-flight & Context Recovery

**Before starting, verify:**
1. Read `docs/MANIFESTO.md` - Locate current story
2. Read `SKILLS-CONSULTED.md` - Identify loaded patterns
3. Check `.agent/rules.md` - Activate relevant rules (15 LionLab Rules)

---

### Fase 1: Business Context (B)

**Objective:** Deep business analysis with quantified metrics.

**Deliverable:** `docs/01_Planejamento/historia-XXX/fase-1-business.md`

**Requirements (Verdent Standard):**
- ✅ Minimum 300 lines
- ✅ 5+ paragraphs analyzing business impact
- ✅ Quantified KPIs (e.g., "Uptime 99.9%", "Latency < 200ms")
- ✅ Explicit tech stack mentions (e.g., "FastAPI", "React Query", "Trinity-Large")

**Agent:** Use `pm` (Product Manager) or `analyst` (Business Analyst)

**Example Command:**
```
Use the pm agent to create fase-1-business.md:

CONTEXT:
- User Request: $ARGUMENTS
- Output: docs/01_Planejamento/historia-XXX/fase-1-business.md
- Standard: Verdent (300+ lines, quantified metrics)

TASK: Analyze business context with deep impact analysis.
```

---

### Fase 2: Methods & Approaches (M)

**Objective:** Compare 3+ technical approaches with pros/cons and ROI.

**Deliverable:** `docs/01_Planejamento/historia-XXX/fase-2-methods.md`

**Requirements (Verdent Standard):**
- ✅ Minimum 250 lines
- ✅ 3+ distinct approaches
- ✅ Each with Pros, Cons, Financial/Technical impact
- ✅ Justified final decision based on quantifiable metrics

**Agent:** Use `architect` (Winston - System Architect)

**Example Command:**
```
Use the architect agent to create fase-2-methods.md:

CONTEXT:
- Business Context: (summary of fase-1)
- Output: docs/01_Planejamento/historia-XXX/fase-2-methods.md
- Standard: Verdent (250+ lines, 3+ approaches)

TASK: Compare technical approaches with detailed analysis.
```

---

### Fase 3: Architecture & Integration (A)

**Objective:** Create technical blueprint with Mermaid diagrams.

**Deliverable:** `docs/01_Planejamento/historia-XXX/fase-3-architecture.md`

**Requirements (Verdent Standard):**
- ✅ Minimum 400 lines
- ✅ Mermaid diagram (5-7 components minimum)
- ✅ Exact file paths (e.g., `src/adapters/provider-adapter.ts`)
- ✅ Complete TypeScript type definitions with real examples
- ✅ Integration contracts

**Agent:** Use `architect` (Winston) + `database-architect` (if DB changes)

**Example Command:**
```
Use the architect agent to create fase-3-architecture.md:

CONTEXT:
- Business: (summary of fase-1)
- Method Chosen: (decision from fase-2)
- Output: docs/01_Planejamento/historia-XXX/fase-3-architecture.md
- Standard: Verdent (400+ lines, Mermaid diagram, exact paths)

TASK: Create technical blueprint with diagrams and contracts.
```

---

### Fase 4: Design & Validation (D)

**Objective:** Define implementation details, test plan, and Definition of Done.

**Deliverable:** `docs/01_Planejamento/historia-XXX/fase-4-design.md`

**Requirements (Verdent Standard):**
- ✅ Minimum 500 lines
- ✅ 12+ test cases (success, failure, timeouts, retries, fallbacks)
- ✅ Definition of Done checklist
- ✅ Risk matrix (Risk | Probability | Impact | Mitigation)

**Agent:** Use `dev` (James - Full Stack Developer) + `qa` (Quinn - QA/Test Architect)

**Example Command:**
```
Use the dev agent to create fase-4-design.md:

CONTEXT:
- Architecture: (summary of fase-3)
- Output: docs/01_Planejamento/historia-XXX/fase-4-design.md
- Standard: Verdent (500+ lines, 12+ test cases, DoD)

TASK: Define implementation with comprehensive test plan.
```

---

### 🚪 Quality Gates (Mandatory)

After Fase 4, **BEFORE implementation**, run validation:

```bash
# 1. Quick Check (Verdent + Rules)
python .agent/scripts/checklist.py .

# 2. Verify BMAD compliance
# - fase-1-business.md: 300+ lines ✅
# - fase-2-methods.md: 250+ lines ✅
# - fase-3-architecture.md: 400+ lines + Mermaid ✅
# - fase-4-design.md: 500+ lines + 12+ tests ✅
```

---

### Implementation Phase (After Gates Pass)

**Only after quality gates pass:**

1. **Execute Implementation**
   ```
   Use the dev agent to implement based on fase-4-design.md
   ```

2. **Run Validation Scripts**
   ```bash
   # Security
   python .agent/scripts/security_scanner.py .
   
   # Tests
   python .agent/scripts/test_runner.py .
   
   # Full Verification
   python .agent/scripts/verify_all.py . --url <URL>
   ```

3. **Update Documentation**
   - `docs/CHATLOG.md` - Technical summary
   - `SKILLS-CONSULTED.md` - Skills and rules used

---

## Output Format

```markdown
## 🎯 BMAD Execution Complete

### Historia: [XXX]
[Story name]

### Phases Completed

| Phase | Document | Lines | Status |
|-------|----------|-------|--------|
| Fase 0 | Pre-flight | N/A | ✅ |
| Fase 1 | fase-1-business.md | 342 | ✅ |
| Fase 2 | fase-2-methods.md | 278 | ✅ |
| Fase 3 | fase-3-architecture.md | 456 | ✅ |
| Fase 4 | fase-4-design.md | 534 | ✅ |

### Quality Gates

- ✅ Verdent Standard: All phases meet line count minimums
- ✅ Mermaid Diagrams: fase-3 contains 1 diagram
- ✅ 15 Rules LionLab: No violations (Rule-01, 03, 04 validated)
- ✅ Test Coverage: 12 test cases defined

### Implementation Ready

All BMAD phases complete. Ready to implement.

**Next Steps:**
1. Review all 4 phase documents
2. Approve for implementation
3. Run `/create` or invoke `dev` agent

**Artifacts:**
- [fase-1-business.md](file:///path/to/fase-1-business.md)
- [fase-2-methods.md](file:///path/to/fase-2-methods.md)
- [fase-3-architecture.md](file:///path/to/fase-3-architecture.md)  
- [fase-4-design.md](file:///path/to/fase-4-design.md)
```

---

## Examples

```
/bmad-full implement telegram stars payment integration
/bmad-full add multi-tenant authentication with JWT
/bmad-full create analytics dashboard with real-time metrics
```

---

## Key Principles

- **Depth over Speed** - This is Enterprise-Grade documentation
- **Quantified Metrics** - No vague statements, only numbers
- **Visual Blueprints** - Mermaid diagrams are mandatory in Fase 3
- **Test-First Mindset** - 12+ test cases defined before coding
- **Compliance Enforced** - 15 Rules LionLab validated automatically

---

## 🔴 CRITICAL: When NOT to Use

**DO NOT use `/bmad-full` for:**
- Simple bug fixes → Use `/debug`
- Quick feature additions → Use `/create`
- UI-only changes → Use `/ui-ux-pro-max`
- Exploratory work → Use `/brainstorm`

**USE `/bmad-full` ONLY for:**
- Complex multi-component features
- System-wide architectural changes
- Features requiring business justification
- Enterprise-grade implementations
