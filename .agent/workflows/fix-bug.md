---
description: Systematically fix bugs with root cause analysis and regression tests
---

# /fix-bug - Systematic Bug Fixing Workflow

**Purpose**: Fix bugs with proper root cause analysis  
**Duration**: 15-30min  
**Integration**: Uses @debugger skill + /orchestrate

---

## When to Use

- Production crashes or errors
- Race conditions or timing issues
- Memory leaks or performance degradation
- Unexpected behavior or incorrect output
- Regression bugs after deployments

---

## Input Required

1. **Bug Description**: What's broken
2. **Reproduction Steps**: How to reproduce (if known)
3. **Expected vs Actual**: What should happen vs what happens
4. **Environment**: Where bug occurs (prod/staging/dev)

**Example**:
```
Bug: User login fails with 500 error
Repro: 1. Go to /login 2. Enter valid credentials 3. Click submit
Expected: Redirect to /dashboard
Actual: 500 Internal Server Error
Environment: Production only
```

---

## Workflow Phases

### Phase 0: Bug Reproduction

**Skill**: `systematic-debugging`

**Tasks**:
1. Set up reproduction environment
2. Execute reproduction steps
3. Capture error logs/stack traces
4. Verify bug is consistent
5. Document exact failure point

**Output**: `reproduction-{bug-id}.md`

**Format**:
```markdown
## Reproduction Confirmed

- Status: ✅ Reproduced locally
- Frequency: 100% (consistent)
- Error: "Cannot read property 'id' of undefined"
- Stack Trace: [full trace]
- Relevant Logs: [logs]
```

---

### Phase 1: Root Cause Analysis

**Skill**: `systematic-debugging`

**Tasks**:
1. Analyze stack trace
2. Identify root cause (not just symptoms)
3. Trace data flow to failure point
4. Check for edge cases
5. Document why bug exists

**Output**: `root-cause-{bug-id}.md`

**Format**:
```markdown
## Root Cause

**Immediate Cause**: Missing null check on user.profile
**Underlying Cause**: Profile can be null for new users
**Why It Exists**: Assumption that all users have profiles
**When It Fails**: First login before profile creation
```

---

### Phase 2: Fix Proposals

**Agent**: @debugger + @architect

**Tasks**:
1. Generate 2-3 fix approaches
2. Analyze trade-offs
3. Identify potential side effects
4. Estimate fix complexity

**Output**: `fix-proposals-{bug-id}.md`

**Proposal Format**:
```markdown
## Fix Option 1: Defensive Check
```typescript
const profile = user.profile ?? createDefaultProfile()
```
- Pros: Quick fix, minimal changes
- Cons: Hides symptom, doesn't fix root cause
- Risk: Low
- Effort: 30min

## Fix Option 2: Async Profile Creation
```typescript
await ensureProfileExists(user.id)
const profileprofile = user.profile
```
- Pros: Fixes root cause
- Cons: Requires migration for existing users
- Risk: Medium (migration complexity)
- Effort: 4h

## Recommendation: Option 2 (root cause fix)
```

---

### GATE 1: Choose Fix Approach

**Pattern**: `approval-gate`

**Options**:
1. **Quick Fix** - Implement fastest option (defensive)
2. **Root Cause Fix** - Fix underlying issue
3. **Hybrid** - Quick fix + root cause in separate PR
4. **Brainstorm** - Explore more alternatives
5. **Pause** - Research more before deciding

---

### Phase 3: Fix Implementation

**Workflow**: `/orchestrate`

**Context**:
- Bug reproduction steps
- Root cause analysis
- Chosen fix approach

**Agents**:
- @dev (implementation)
- @qa (testing)

**Output**:
- Fixed code
- Regression tests
- Manual test plan

---

### Phase 4: Regression Test Strategy

**Skill**: `testing-patterns`

**Tasks**:
1. Create test that would have caught this bug
2. Add edge case tests
3. Verify fix doesn't break existing functionality
4. Add integration tests if needed

**Output**: `tests/regression/test_{bug_id}.py`

**Test Structure**:
```python
def test_login_with_new_user_no_profile():
    """Regression test for bug #123"""
    user = create_user_without_profile()
    response = login(user)
    assert response.status_code == 200
    assert response.redirect == "/dashboard"
```

---

### Phase 5: Verification

**Agent**: @qa

**Tasks**:
1. Run regression tests
2. Manual verification in all environments
3. Check fix works for all edge cases
4. Performance impact validation
5. Sign-off

**Output**: `verification-{bug-id}.md`

---

## Output Files

1. `reproduction-{bug-id}.md` - Bug reproduction details
2. `root-cause-{bug-id}.md` - Root cause analysis
3. `fix-proposals-{bug-id}.md` - Fix options
4. Fixed code files
5. `tests/regression/test_{bug_id}.py` - Regression tests
6. `verification-{bug-id}.md` - QA sign-off

---

## Example Usage

```bash
# Fix production login bug
/fix-bug

# Agent will ask:
> Bug description: Login fails with 500 error for new users
> Reproduction steps: [provided above]
> Expected vs Actual: [provided above]
> Environment: Production

# Workflow executes:
# 1. Reproduces locally (confirms bug)
# 2. Identifies root cause (missing profile)
# 3. Proposes 2 fixes (quick vs root cause)
# 4. User chooses root cause fix
# 5. /orchestrate implements fix + migration
# 6. Generates regression tests
# 7. QA validates fix

# Result: Bug fixed + tests prevent regression
```

---

## Integration Points

**Patterns Used**:
- `approval-gate` (1 gate)
- `agent-router` (debugger specialist selection)
- `state-manager` (pause if research needed)

**Skills Used**:
- `systematic-debugging` (4-phase debug methodology)
- `testing-patterns` (regression test generation)
- `clean-code` (fix quality)

**Workflows Called**:
- `/orchestrate` (Phase 3 fix implementation)

---

## Advanced Features

**Priority Bugs** (skip analysis):
```markdown
// turbo
Phase 3: Implementation
```

**Hotfix Mode** (immediate production fix):
```bash
/fix-bug --hotfix --branch hotfix/bug-123
```

**Batch Bug Fixing**:
```bash
/fix-bug --batch bugs.yaml
```

---

## Best Practices

1. **Always Reproduce**: Don't fix what you can't reproduce
2. **Root Cause > Symptom**: Fix underlying issue, not just errors
3. **Tests First**: Write regression test bef ore fixing
4. **Document Everything**: Future you will thank you
5. **Verify Thoroughly**: Test in all environments

---

## Debugging Checklist

- [ ] Bug reproduced consistently
- [ ] Root cause identified (not symptom)
- [ ] Fix addresses root cause
- [ ] Regression tests added
- [ ] No side effects introduced
- [ ] Verified in all environments
- [ ] Documentation updated

---

**Version**: 1.0  
**Created**: Sprint 4  
**Pattern**: debugging  
**Status**: Production Ready
