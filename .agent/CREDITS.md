# Credits - Genesis Kit v3.0

**Date**: 2026-02-05  
**Version**: 3.0.0

---

## 🎯 BMAD Method Foundation

Genesis Kit workflows and agent implementations were **adapted from the BMAD Method** (Business → Methods → Architecture → Design), a structured AI agent methodology created by the BMAD team.

---

## 📦 Original BMAD Components

### Workflows (186 files migrated)

**From `_bmad/bmm/workflows/`** → **To `.agent/workflows/bmad-method/`**:
- Analysis workflows (create-product-brief, research)
- Planning workflows (create-prd, edit-prd, validate-prd)
- Architecture workflows (create-architecture, create-epics-and-stories)
- Implementation workflows (sprint-planning, code-review, dev-story)
- Total: 169 workflow files

**From `_bmad/core/workflows/`** → **To `.agent/workflows/bmad-core/`**:
- Core orchestration workflows
- Brainstorming and party-mode
- Total: 17 workflow files

### Agent Definitions (9 agents)

**Original agents** (`_bmad/bmm/agents/*.md`):
- `analyst.md` - Business Analyst
- `architect.md` - System Architect (Winston)
- `dev.md` - Developer (James)
- `pm.md` - Product Manager (John)
- `qa.md` - QA Engineer (Quinn)
- `sm.md` - Scrum Master (Bob)
- `ux-designer.md` - UX Designer (Sally)
- `tech-writer.md` - Technical Writer
- `quick-flow-solo-dev.md` - Rapid Development Flow

---

## 🔄 Genesis Kit Adaptations

### Renamed Workflows (56 files)

**Wrapper workflows** (`bmad-bmm-*` → `genesis-*`):
- `genesis-create-prd.md` (from `bmad-bmm-create-prd.md`)
- `genesis-create-architecture.md` (from `bmad-bmm-create-architecture.md`)
- `genesis-sprint-planning.md` (from `bmad-bmm-sprint-planning.md`)
- ... (44 more workflows)

**Agent redirects** (`bmad-agent-bmm-*` → `genesis-agent-*`):
- `genesis-agent-architect.md` (from `bmad-agent-bmm-architect.md`)
- `genesis-agent-dev.md` (from `bmad-agent-bmm-dev.md`)
- `genesis-agent-qa.md` (from `bmad-agent-bmm-qa.md`)
- ... (6 more agents)

### Path Migrations

**Updated all references**:
```
FROM: {project-root}/_bmad/bmm/workflows/...
TO:   {project-root}/.agent/workflows/bmad-method/...

FROM: {project-root}/_bmad/core/workflows/...
TO:   {project-root}/.agent/workflows/bmad-core/...

FROM: {project-root}/_bmad/bmm/agents/...
TO:   {project-root}/.agent/agents/...
```

---

## ✨ Key Adaptations Made

1. **Self-contained Structure**: All workflows now reside in `.agent/workflows/`
2. **Unified Agent Directory**: All agents consolidated in `.agent/agents/`
3. **Consistent Naming**: Renamed to `genesis-*` prefix for clarity
4. **Path Independence**: Removed dependency on external `_bmad/` directory
5. **Preserved Functionality**: All original workflows remain functional

---

## 📜 License & Attribution

### BMAD Method

**Original BMAD Method**: Copyright © BMAD Contributors  
**Original License**: MIT (as per BMAD Method original license)  
**Repository**: https://github.com/bmad-method (if applicable)

### Genesis Kit

**Genesis Kit Adaptations**: Copyright © 2026 Genesis Kit Contributors  
**License**: MIT

---

## 🙏 Acknowledgments

Special thanks to the **BMAD Method creators** for their pioneering work on structured AI agent orchestration and the Business → Methods → Architecture → Design methodology.

Genesis Kit builds upon the BMAD foundation while adapting it for:
- Standalone, portable usage
- Integration with Antigravity IDE
- Extended skill catalog (40+ skills)
- Modern workflow patterns

---

## 📚 References

**BMAD Methodology**:
- Structured 4-phase approach (Business, Methods, Architecture, Design)
- Multi-agent orchestration patterns
- Role-based agent specialization

**Genesis Kit Extensions**:
- 30 specialized agents (9 from BMAD + 21 Antigravity)
- 40+ integrated skills
- 3 reusable patterns (approval-gate, agent-router, workflow-template)
- Production-ready tooling

---

**For more information about BMAD Method, please refer to the original BMAD documentation.**

---

_This credits file documents the origins and adaptations made to BMAD Method workflows and agents within Genesis Kit. All original BMAD functionality has been preserved while being adapted for standalone use._
