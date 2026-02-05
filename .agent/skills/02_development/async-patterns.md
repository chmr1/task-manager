# Async/Await Patterns

## When to Use Async

### I/O Operations (Use Async)
- Database queries
- API calls
- File operations
- Network requests

### CPU-bound Operations (DON'T use Async)
- Heavy calculations
- Data processing
- → Use: Workers, queues, background jobs

## Async/Await Syntax

// ✅ Modern (Async/Await)
async function fetchUser(id) {
  try {
    const response = await fetch(`/api/users/${id}`);
    const user = await response.json();
    return user;
  } catch (error) {
    console.error('Failed to fetch user:', error);
  }
}

// ❌ Old (Promises)
function fetchUser(id) {
  return fetch(`/api/users/${id}`)
    .then(r => r.json())
    .catch(e => console.error(e));
}

// ❌ Very Old (Callbacks)
function fetchUser(id, callback) {
  fetch(`/api/users/${id}`, (err, data) => {
    if (err) callback(err);
    else callback(null, data);
  });
}

Error Handling

// Try/Catch
async function processPayment(paymentId) {
  try {
    const payment = await fetchPayment(paymentId);
    const result = await chargeCard(payment);
    return result;
  } catch (error) {
    if (error.code === 'CARD_DECLINED') {
      return { status: 'DECLINED', error: error.message };
    }
    throw error; // Re-throw unknown errors
  }
}

// Multiple catches
async function complexFlow() {
  try {
    await step1();
    await step2();
    await step3();
  } catch (error) {
    if (error instanceof ValidationError) { /* ... */ }
    else if (error instanceof NetworkError) { /* ... */ }
    else throw error;
  }
}

Parallel vs Sequential

// ❌ Sequential (Slow) - 3 seconds
async function slowFlow() {
  const user = await fetchUser(1);           // 1s
  const posts = await fetchPosts(user.id);   // 1s
  const comments = await fetchComments(posts.id); // 1s
  return { user, posts, comments };
}

// ✅ Parallel (Fast) - 1 second
async function fastFlow() {
  const user = await fetchUser(1);           // 1s
  const [posts, friends] = await Promise.all([
    fetchPosts(user.id),                     // 1s (parallel)
    fetchFriends(user.id)                    // 1s (parallel)
  ]);
  return { user, posts, friends };
}

Queues for Heavy Work

// ❌ Bad - Blocks event loop
async function processLargeFile(data) {
  for (let item of data) {
    await heavyProcessing(item); // Blocks!
  }
}

// ✅ Good - Uses queue
import Queue from 'bull';
const processingQueue = new Queue('file-processing');

processingQueue.process(async (job) => {
  return await heavyProcessing(job.data);
});

app.post('/process', async (req, res) => {
  const job = await processingQueue.add(req.body);
  res.json({ jobId: job.id });
});

Timeouts

// Add timeout to async operations
function withTimeout(promise, ms) {
  return Promise.race([
    promise,
    new Promise((_, reject) =>
      setTimeout(() => reject(new Error('Timeout')), ms)
    )
  ]);
}

// Usage
try {
  const result = await withTimeout(fetchUser(id), 5000); // 5s timeout
} catch (error) {
  console.error('Request timeout or failed');
}

Retry Logic

async function withRetry(fn, maxAttempts = 3, delayMs = 1000) {
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      return await fn();
    } catch (error) {
      if (attempt === maxAttempts) throw error;
      await new Promise(r => setTimeout(r, delayMs * attempt));
    }
  }
}

// Usage
const user = await withRetry(() => fetchUser(id), 3, 1000);


---

### 7-9. Arquivos Adicionais (Resumidos)

Para não ficar muito longo, os arquivos adicionais seguem o mesmo padrão:

- `skill-ux-accessibility.md` - WCAG guidelines, testing
- `skill-security-hardening.md` - OWASP Top 10, encryption
- `skill-data-modeling.md` - Database design patterns

---

## 🗂️ ESTRUTURA FINAL

projeto-root/
├─ docs/
│ ├─ skills/
│ │ ├─ INDICE-SKILLS.md [CRIAR]
│ │ ├─ skill-bmad-method.md [CRIAR]
│ │ ├─ skill-architecture-patterns.md [CRIAR]
│ │ ├─ skill-test-first.md [CRIAR]
│ │ ├─ skill-design-patterns.md [CRIAR]
│ │ ├─ skill-async-patterns.md [CRIAR]
│ │ └─ [outras skills conforme necessário]
│ │
│ └─ 07_implementacoes/
│ ├─ historia-001/
│ │ ├─ fase-1-business.md
│ │ ├─ fase-2-methods.md
│ │ ├─ fase-3-architecture.md
│ │ ├─ fase-4-design.md
│ │ ├─ SKILLS-CONSULTED.md
│ │ └─ RULE-15-COMPLIANCE.md
│ └─ historia-002/
│
├─ .cursor/
│ └─ rules.md [COPIAR ARQUIVO CONSOLIDADO]
│
└─ src/ [seu código]
