---
description: Generate comprehensive test suites for existing code
---

# /add-tests - Automated Test Generation Workflow

**Purpose**: Generate tests for existing code  
**Duration**: 5-15min  
**Integration**: Uses testing-patterns skill

---

## When to Use

- Adding tests to legacy code
- Increasing coverage before refactor
- TDD in reverse (tests after code)
- Pre-deployment coverage boost
- Regression test generation

---

## Input Required

1. **Target**: File path, component, or function name
2. **Test Types**: Which tests to generate (unit/integration/e2e)
3. **Coverage Goal**: Target coverage % (default: 90%)

**Example**:
```
Target: src/auth/login.ts
Test Types: unit, integration
Coverage Goal: 95%
```

---

## Workflow Phases

### Phase 0: Code Analysis

**Skill**: `testing-patterns`

**Tasks**:
1. Scan target code
2. Identify functions/methods
3. Detect dependencies
4. Map data flow
5. Find edge cases

**Output**: `analysis-{target}.md`

**Format**:
```markdown
## Code Analysis

**File**: src/auth/login.ts
**Functions**: 5 public, 3 private
**Dependencies**: bcrypt, jwt, database
**Complexity**: Medium (cyclomatic: 12)
**Edge Cases**: 8 identified
**Current Coverage**: 45%
```

---

### Phase 1: Test Gap Analysis

**Skill**: `testing-patterns`

**Tasks**:
1. Compare existing tests with code
2. Identify untested paths
3. Find missing edge cases
4. Detect integration gaps
5. Calculate coverage deficit

**Output**: `test-gaps-{target}.md`

**Format**:
```markdown
## Test Gaps

**Untested Functions**: 3/5
- validateCredentials() - 0% coverage
- hashPassword() - 60% coverage (missing: empty string case)
- generateToken() - 100% coverage ✅

**Missing Edge Cases**:
- [ ] Null email input
- [ ] SQL injection attempts
- [ ] Concurrent login attempts
- [ ] Expired tokens

**Coverage Deficit**: 45% → 95% (need 50% more)
```

---

### Phase 2: Test Strategy

**Skill**: `testing-patterns`

**Tasks**:
1. Define test types needed (unit/int/e2e)
2. Choose test framework (Jest/Pytest/etc)
3. Plan test structure
4. Identify mocks/fixtures needed
5. Estimate test count

**Output**: `test-strategy-{target}.md`

**Format**:
```markdown
## Test Strategy

**Framework**: Jest + Testing Library
**Test Types**:
- Unit tests: 15 cases (happy path + edge cases)
- Integration tests: 5 cases (DB + API)
- E2E tests: 2 cases (full login flow)

**Mocks Needed**:
- Database client
- JWT library
- Email service

**Fixtures**:
- Valid user credentials
- Expired tokens
- Malformed inputs

**Estimated Coverage**: 96%
```

---

### Phase 3: Test Generation

**Skill**: `testing-patterns` + `clean-code`

**Tasks**:
1. Generate unit tests (all functions)
2. Create integration tests (DB/API)
3. Generate e2e tests (user flows)
4. Create mocks and fixtures
5. Add test utilities if needed

**Output**: Multiple test files

**Example Output**:
```
tests/
├── unit/
│   ├── login.test.ts (15 cases)
│   └── validators.test.ts (8 cases)
├── integration/
│   └── login-flow.test.ts (5 cases)
├── e2e/
│   └── full-login.test.ts (2 cases)
├── fixtures/
│   └── users.ts
└── mocks/
    └── database.ts
```

---

### Phase 4: Coverage Validation

//turbo

**Tasks**:
1. Run all tests
2. Generate coverage report
3. Verify coverage goal met
4. Identify remaining gaps (if any)

**Command**:
```bash
npm run test:coverage
# or
pytest --cov=src/auth tests/
```

**Output**: `coverage-report-{target}.md`

**Format**:
```markdown
## Coverage Report

**Overall**: 96% (Goal: 95%) ✅
**Per File**:
- login.ts: 98%
- validators.ts: 94%

**Uncovered Lines**: 12 total
- Line 45: Error handling edge case (low priority)
- Lines 78-82: Debug logging (excluded)

**Test Results**: 30/30 passing ✅
```

---

## Output Files

1. `analysis-{target}.md` - Code analysis
2. `test-gaps-{target}.md` - Gap analysis
3. `test-strategy-{target}.md` - Test plan
4. `tests/**/*.test.ts` - Generated tests
5. `tests/fixtures/*.ts` - Test fixtures
6. `tests/mocks/*.ts` - Mock objects
7. `coverage-report-{target}.md` - Coverage validation

---

## Example Usage

```bash
# Add tests to login module
/add-tests

# Agent will ask:
> Target: src/auth/login.ts
> Test types: unit, integration
> Coverage goal: 95%

# Workflow executes:
# 1. Analyzes login.ts (5 functions, 45% coverage)
# 2. Identifies gaps (3 untested functions, 8 edge cases)
# 3. Plans strategy (15 unit + 5 int tests, Jest)
# 4. Generates all tests + mocks + fixtures
# 5. Runs coverage (achieves 96%)

# Result: 30 tests generated, 96% coverage achieved
```

---

## Test Generation Patterns

### Unit Test Template

```typescript
describe('validateCredentials', () => {
  it('should accept valid email and password', () => {
    const result = validateCredentials('user@example.com', 'Pass123!')
    expect(result.valid).toBe(true)
  })
  
  it('should reject null email', () => {
    expect(() => validateCredentials(null, 'Pass123!'))
      .toThrow('Email is required')
  })
  
  it('should reject short password', () => {
    const result = validateCredentials('user@example.com', '123')
    expect(result.valid).toBe(false)
    expect(result.error).toBe('Password too short')
  })
})
```

### Integration Test Template

```typescript
describe('Login Flow Integration', () => {
  let db: Database
  
  beforeEach(async () => {
    db = await setupTestDB()
    await db.seed('users')
  })
  
  it('should login user and create session', async () => {
    const response = await loginUser({
      email: 'test@example.com',
      password: 'validPassword'
    })
    
    expect(response.token).toBeDefined()
    expect(response.user.email).toBe('test@example.com')
    
    const session = await db.sessions.findByToken(response.token)
    expect(session).toBeDefined()
  })
})
```

---

## Integration Points

**Skills Used**:
- `testing-patterns` (test generation + AAA pattern)
- `tdd-workflow` (RED-GREEN-REFACTOR cycle)
- `clean-code` (test quality)

**Patterns Used**:
- `agent-router` (select test framework specialist)

---

## Advanced Options

**Quick Mode** (skip analysis):
```bash
/add-tests --quick src/auth/login.ts
```

**Batch Testing**:
```bash
/add-tests --batch components.yaml
```

**Framework Specific**:
```bash
/add-tests --framework jest
/add-tests --framework pytest
/add-tests --framework playwright
```

---

## Best Practices

1. **Test Pyramid**: More unit tests than integration/e2e
2. **AAA Pattern**: Arrange, Act, Assert
3. **One Assertion**: Prefer one assert per test
4. **Descriptive Names**: Test name = documentation
5. **Independent Tests**: No test dependencies
6. **Fast Tests**: Unit tests < 100ms

---

## Coverage Goals

| Code Type | Target Coverage |
|-----------|----------------|
| **Critical paths** | 100% |
| **Business logic** | 95%+ |
| **Utils/helpers** | 90%+ |
| **UI components** | 80%+ |
| **Config/constants** | 70%+ |

---

**Version**: 1.0  
**Created**: Sprint 4  
**Pattern**: testing  
**Status**: Production Ready
