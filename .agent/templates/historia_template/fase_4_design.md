## 🎨 FASE 4 - DESIGN (Estrutura Detalhada e Testes)

### Template

```markdown
# Fase 4 - [Título da Feature]

## 🎯 Objetivo

## 📁 Estrutura de Código

\`\`\`
project/
├─ src/
│  ├─ agents/
│  │  └─ feature/
│  │     ├─ types.ts
│  │     ├─ config.ts
│  │     └─ manager.ts
│  └─ utils/
└─ __tests__/
   └─ feature.test.ts
\`\`\`

## 🧪 Testes Necessários (12 casos mínimo)

1. **Sucesso no primary model**
   - Setup: Mock success
   - Assert: resultado correto
   - Validação: ✅

2. **Retry + fallback**
   - Setup: Falha → Success
   - Assert: attempt counter
   - Validação: ✅

3-12. [Adicionar 10 casos mais]

**Coverage:**
- Statements: >90%
- Branches: >85%
- Lines: >90%

## ✅ Definition of Done

| Item | Critério |
|------|---------|
| Compilação | \`pnpm build\` OK |
| Testes | 12+ passam |
| Coverage | >90% |
| Docs | Completa |
| Security | API keys em .env |

## 🚨 Riscos

| Risco | Prob | Impacto | Mitigação |
|-------|------|--------|-----------|
| ... | ... | ... | ... |
```