## 📐 FASE 3 - ARCHITECTURE (Componentes e Integração)

### Template

```markdown
# Fase 3 - [Título da Feature]

## 🎯 Objetivo Arquitetural
- **Componentes:** [lista]
- **Data flow:** [entrada → saída]

## 🏗️ Diagrama de Arquitetura

\`\`\`mermaid
graph TB
    A[Input] --> B[Processo]
    B --> C[Output]
    style A fill:#90EE90
    style B fill:#87CEEB
    style C fill:#FFE4B5
\`\`\`

## 📦 Componentes Detalhados

### Componente 1: [Nome Específico]
**Localização:** \`src/path/to/file.ts\`
**Responsabilidade:** [específica]

**Interfaces:**
\`\`\`typescript
export interface ExampleInterface {
  field1: string;    // Ex: "value"
  field2: number;    // Ex: 1000
}
\`\`\`

**Dependências:**
- dep1
- dep2

**Validação:**
- [ ] TypeScript compila
- [ ] Tipo-seguro

## ✅ Validação

**Matriz de Rastreabilidade:**
| Componente | Arquivo | Status |
|-----------|---------|--------|
| 1 | types.ts | ✅ |
| 2 | config.ts | ✅ |
```