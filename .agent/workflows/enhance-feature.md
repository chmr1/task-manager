---
description: Enhance existing features with new capabilities systematically
---

# /enhance-feature - Feature Enhancement Workflow

**Purpose**: Improve existing features with new capabilities  
**Duration**: 10-20min  
**Integration**: Uses @architect + /orchestrate

---

## When to Use

- Add validation to existing forms
- Improve performance of queries/APIs
- Add caching to endpoints
- Enhance UI/UX of components
- Add new options to existing features

---

## Input Required

1. **Feature Description**: What feature to enhance
2. **Current State**: Brief description of current implementation
3. **Enhancement Goal**: What improvement you want

**Example**:
```
Feature: User login form
Current: Basic email/password validation
Goal: Add 2FA support + remember me option
```

---

## Workflow Phases

### Phase 0: Feature Analysis

**Agent**: @architect

**Tasks**:
1. Locate feature code (files, components)
2. Analyze current implementation
3. Identify dependencies and constraints
4. Document current behavior

**Output**: `analysis-{feature}.md`

---

### Phase 1: Enhancement Proposals

**Agent**: @architect

**Tasks**:
1. Generate 3 enhancement approaches
2. Compare pros/cons for each
3. Estimate effort (S/M/L)
4. Identify breaking changes

**Output**: `proposals-{feature}.md`

**Proposal Format**:
```markdown
## Option 1: [Name]
- Pros: Fast, minimal changes
- Cons: Technical debt
- Effort: Small (2-4h)
- Breaking: No

## Option 2: [Name]
- Pros: Clean architecture
- Cons: More complex
- Effort: Medium (4-8h)
- Breaking: Yes (migration needed)

## Option 3: [Name]
- Pros: Best performance
- Cons: Highest complexity
- Effort: Large (8-16h)
- Breaking: No
```

---

### GATE 1: Choose Enhancement Approach

**Pattern**: `approval-gate`

**Options**:
1. **Option 1** - Implement fastest approach
2. **Option 2** - Implement balanced approach
3. **Option 3** - Implement most comprehensive
4. **Brainstorm** - Explore alternative approaches
5. **Pause** - Save state for later

**Decision Recorded**: `.bmad-state.json`

---

### Phase 2: Implementation Plan

**Agent**: @architect

**Tasks**:
1. Create detailed implementation plan
2. Define test strategy
3. Identify migration steps (if breaking)
4. Create rollback plan

**Output**: `PLAN-enhance-{feature}.md`

---

### GATE 2: Approve Implementation Plan

**Pattern**: `approval-gate`

**Options**:
1. **Approve** - Proceed to implementation
2. **Edit** - Modify plan
3. **Redo** - Generate new plan
4. **Pause** - Save for later

---

### Phase 3: Implementation

**Workflow**: `/orchestrate`

**Context**:
- Feature analysis
- Chosen enhancement approach
- Implementation plan

**Agents**: Auto-selected by agent-router
- @dev (implementation)
- @qa (testing)
- @frontend-specialist or @backend-specialist (as needed)

**Output**:
- Enhanced code
- Tests (unit + integration)
- Migration guide (if breaking)

---

### Phase 4: Verification

**Agent**: @qa

**Tasks**:
1. Run all tests (existing + new)
2. Verify enhancement works as expected
3. Check for regressions
4. Performance validation

**Output**: `verification-{feature}.md`

---

## Output Files

1. `analysis-{feature}.md` - Feature analysis
2. `proposals-{feature}.md` - 3 enhancement options
3. `PLAN-enhance-{feature}.md` - Implementation plan
4. `verification-{feature}.md` - QA validation
5. Enhanced code files
6. New test files

---

## Example Usage

```bash
# Enhance login form with 2FA
/enhance-feature

# Agent will ask:
> Feature to enhance: User login form
> Current state: Basic email/password auth
> Enhancement goal: Add 2FA + remember me

# Workflow executes:
# 1. Analyzes current login.tsx
# 2. Proposes 3 approaches (SMS vs TOTP vs Magic Link)
# 3. User chooses TOTP
# 4. Generates implementation plan
# 5. /orchestrate implements
# 6. QA validates

# Result: Login with 2FA working + tests
```

---

## Integration Points

**Patterns Used**:
- `approval-gate` (2 gates)
- `agent-router` (auto-select specialists)
- `state-manager` (pause/resume support)

**Skills Used**:
- `architecture` (analysis + proposals)
- `clean-code` (implementation quality)
- `testing-patterns` (test generation)

**Workflows Called**:
- `/orchestrate` (Phase 3 implementation)

---

## Advanced Options

**Turbo Mode** (skip gates):
```markdown
// turbo
Phase 3: Implementation
```

**Batch Enhancement** (multiple features):
```bash
/enhance-feature --batch features.yaml
```

---

## Tips

1. **Be Specific**: Vague goals = vague proposals
2. **Review Options**: Don't always pick fastest
3. **Test Coverage**: Ensure tests cover enhancement
4. **Migration Plan**: If breaking, test migration thoroughly

---

**Version**: 1.0  
**Created**: Sprint 4  
**Pattern**: enhancement  
**Status**: Production Ready
