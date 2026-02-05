# 📜 Manifesto do Projeto - Genesis

**Propósito**: Este documento é o "Norte" do projeto. Ele orienta agentes de IA e desenvolvedores sobre a estrutura de negócio, a evolução das histórias e onde encontrar contexto sem desperdiçar janela de contexto, além de garantir a continuidade do trabalho mesmo após resets de sessão.

---

## 🎯 Divisão de Responsabilidades

Para manter a eficiência e evitar alucinações, entenda a separação mestre:

1.  **Pasta `docs/` (Contexto do Projeto)**: Contém o **O QUÊ**. Diz respeito às regras de negócio, arquitetura de solução, histórico de decisões e planejamento de histórias.
2.  **Pasta `.agent/` (Orquestração do Agente)**: Contém o **COMO**. Diz respeito às regras de conduta (rules), habilidades técnicas (skills) e modelos de documentos (templates).

---

## 🔎 Fluxo de Navegação (Para Agentes)

Ao ser ativado em uma nova sessão, o agente deve seguir **obrigatoriamente** esta sequência de leitura para se situar:

1.  **`docs/MANIFESTO.md`** (Este arquivo): Entenda a estrutura e o estado atual do projeto.
2.  **`docs/ARCHITECTURE.md`**: Entenda o design e a tecnologia do sistema.
3.  **`docs/CHATLOG.md`** e **`docs/CHANGELOG.md`**: Veja o que foi decidido e o que mudou recentemente.
4.  **`.agent/MANIFESTO.md`**: Entenda quais ferramentas e regras aplicar para executar as tarefas.
5.  **`docs/01_Planejamento/`**: Acesse a história atual (`historia-XXX`) se a tarefa for de implementação.
6.  **Recuperar Estado**: Ler o arquivo `SKILLS-CONSULTED.md` da história para saber quais habilidades já foram carregadas e onde o trabalho parou.

---

## 🧭 Estrutura de Pastas de Contexto (`docs/`)

O diretório `docs/` está organizado para facilitar o acesso granular à informação:

- **`01_Planejamento/`**: Repositório de Histórias de Usuário (BMAD). É onde o trabalho nasce e é detalhado.
- **SKILLS-CONSULTED.md**: (Dentro de cada história) Funciona como a memória de longo prazo. Evita que o agente precise "reaprender" o projeto a cada novo chat.
- **`02_Chat/`**: Exportações de conversas críticas. Serve como memória externa para consultar detalhes técnicos discutidos anteriormente.
- **`03_Setup/`**: Guia de configurações e ambiente. Essencial para quando o agente precisa atualizar o stack ou o ambiente de dev.
- **`04_Troubleshooting/`**: Base de conhecimento de erros e soluções encontrados durante o percurso.
- **`05_Arquivo/`**: Depósito de artefatos obsoletos ou temporários. Mantém as outras pastas limpas.
- **`ARCHITECTURE.md`**: Documento central de design do sistema.
- **`CHANGELOG.md`**: Registro cronológico de entregas.
- **`CHATLOG.md`**: Resumo executivo de decisões tomadas em chat.
- **`README.md`**: Visão geral e índice rápido.

---

## 🛠️ Regras de Manutenção de Contexto

Para evitar o estouro da janela de contexto e manter o projeto escalável:

### 1. Documentação Progressiva
O agente não deve ler todas as pastas de uma vez. O `docs/MANIFESTO.md` direciona para a pasta numerada específica. Se o problema é um bug, vá direto para `04_Troubleshooting/`.

### 2. Ciclo de Vida da História
As histórias em `01_Planejamento/` devem ser numeradas sequencialmente (ex: `historia-001`, `historia-002`). Ao evoluir uma implementação, o agente deve buscar o diretório da história correspondente.

### 3. Registro de Decisão
Decisões de arquitetura ou mudanças de rumo discutidas no chat **devem** ser resumidas no `docs/CHATLOG.md` ao final de cada tarefa importante.

---

## 💡 Princípio Genesis

> "Organize para que a IA não precise lembrar de tudo, mas saiba onde encontrar qualquer coisa."

A estrutura minimalista na raiz e a profundidade hierarquizada em `docs/` garantem que o agente atue como um especialista focado, e não como um generalista confuso.

---

## 📋 FAQ - Perguntas Frequentes

### Q1: Por que o agente precisa ler este arquivo primeiro?
**R**: O MANIFESTO funciona como um "mapa" que evita que o agente vague pelo repositório tentando entender o contexto. Ele fornece a rota exata de navegação, economizando tokens e tempo.

### Q2: O que acontece se eu pular a leitura do `SKILLS-CONSULTED.md`?
**R**: O agente terá que "redescobrir" quais padrões técnicos usar, desperdiçando tokens e gerando planos potencialmente inconsistentes com decisões anteriores.

### Q3: Quando devo atualizar o `CHATLOG.md`?
**R**: Sempre que:
- Uma decisão de arquitetura importante for tomada
- Houver mudança de rumo no projeto
- Um problema crítico for resolvido e a solução precisar ser documentada

### Q4: Como sei qual pasta usar para um novo arquivo?
**R**: Siga a hierarquia numerada:
- `01_Planejamento/` - Histórias e fases BMAD
- `02_Chat/` - Exportações de conversas longas
- `03_Setup/` - Scripts de configuração e ambiente
- `04_Troubleshooting/` - Erros documentados com soluções
- `05_Arquivo/` - Tudo que está obsoleto mas pode ser útil futuramente

### Q5: Posso renomear a estrutura de pastas?
**R**: Não recomendado. A numeração `01-05` está alinhada com a ordem de leitura que o agente espera. Renomear quebrará as referências em `.agent/MANIFESTO.md` e `.agent/rules.md`.

---

## 🔄 Fluxo de Trabalho Completo (Exemplo Prático)

### Cenário: Nova História - Implementar Autenticação JWT

#### 1. **Início da Sessão** (Agente ativado)
```
Agente lê: docs/MANIFESTO.md
Agente identifica: docs/01_Planejamento/ (próxima história: historia-003)
```

#### 2. **Recuperação de Estado** (Se história já existe)
```
Agente lê: docs/01_Planejamento/historia-003/SKILLS-CONSULTED.md
Encontra: 
  - skill-security-hardening (Rule-01, Rule-04)
  - skill-async-patterns (Rule-02)
  - skill-test-first (Rule-10)
```

#### 3. **Carregamento Seletivo**
```
Agente carrega apenas:
  .agent/skills/03_specialized/security-hardening.md
  .agent/skills/02_development/async-patterns.md
  .agent/skills/02_development/test-first.md
  
Agente ignora:
  .agent/skills/03_specialized/telegram-patterns.md (irrelevante)
  .agent/skills/03_specialized/ux-accessibility.md (irrelevante)
```

#### 4. **Execução BMAD**
```
Fase 1 (Business):
  - Agente lê: .agent/rules/rule-00-bmad-orchestration.md
  - Agente cria: docs/01_Planejamento/historia-003/fase-1-business.md
  - Profundidade: 300-400 linhas (padrão Verdent)

Fase 2 (Methods):
  - Agente compara: JWT vs Session Cookies vs OAuth
  - Agente cria: docs/01_Planejamento/historia-003/fase-2-methods.md

Fase 3 (Architecture):
  - Agente ativa: .agent/rules/rule-06-clean-architecture.md
  - Agente desenha: Diagrama Mermaid com 7+ componentes
  - Agente cria: docs/01_Planejamento/historia-003/fase-3-architecture.md

Fase 4 (Design):
  - Agente ativa: .agent/rules/rule-10-test-first.md
  - Agente define: 12 casos de teste (mínimo 8)
  - Agente cria: docs/01_Planejamento/historia-003/fase-4-design.md
```

#### 5. **Finalização**
```
Agente atualiza: docs/CHATLOG.md
Entrada:
  Data: 2026-02-04
  História: 003 - Autenticação JWT
  Decisão: Escolhido JWT sobre Session Cookies por escalabilidade stateless
  Impacto: Requer Redis para blacklist de tokens revogados
```

---

## 🎯 Checklist de Validação (Para o Agente)

Antes de finalizar qualquer fase BMAD, o agente deve verificar:

### ✅ Fase 1 (Business)
- [ ] KPI quantificado definido (ex: "Uptime 99.9%")
- [ ] Problema de negócio explicado em 5+ parágrafos
- [ ] Stack tecnológico nomeado explicitamente
- [ ] Impacto financeiro estimado (ex: "Economia de $80k/ano")

### ✅ Fase 2 (Methods)
- [ ] Pelo menos 3 abordagens comparadas
- [ ] Prós e contras técnicos listados
- [ ] Escolha justificada com métricas (não apenas preferência)
- [ ] Trade-offs de escalabilidade documentados

### ✅ Fase 3 (Architecture)
- [ ] Diagrama Mermaid com mínimo 5 componentes
- [ ] Caminhos de arquivo exatos citados (ex: `src/adapters/auth-adapter.ts`)
- [ ] Tipos TypeScript completos (ou interfaces)
- [ ] Fluxo de dados mapeado (request → response)

### ✅ Fase 4 (Design)
- [ ] Mínimo 8 casos de teste listados
- [ ] Definition of Done (DoD) com checklist
- [ ] Matriz de riscos (Risco | Probabilidade | Mitigação)
- [ ] Cobertura de código > 80% planejada

---

## 🚨 Antipadrões (O Que NÃO Fazer)

### ❌ Antipadrão 1: Resumo Genérico
```markdown
### Arquitetura
- Vamos usar camadas
- Backend em Node.js
- Banco de dados PostgreSQL
```
**Problema**: Não cita caminhos, não quantifica, não visualiza.

### ✅ Solução Verdent
```markdown
### Arquitetura
Camada de serviço isolada em `src/services/auth-service.ts` com:
- Rate limiting: 100 req/min por IP
- Timeout de conexão: 15000ms
- Pool de conexões: min=10, max=50
```
```mermaid
graph LR
    A[Client] -->|POST /auth/login| B[auth-router.ts]
    B --> C[auth-service.ts]
    C --> D[jwt-manager.ts]
    C --> E[user-repository.ts]
    E --> F[(PostgreSQL)]
```


---

### ❌ Antipadrão 2: Skipping Skills
```markdown
# Historia-005: Criar Dashboard

# Fase 1: Business
[... conteúdo ...]

# SKILLS-CONSULTED.md
(vazio ou ausente)
```
**Problema**: Próxima sessão, agente não sabe quais padrões foram usados.

### ✅ Solução Verdent
```markdown
# SKILLS-CONSULTED.md

## Skills Ativadas

- **bmad-method** (Metodologia completa)
- **architecture-patterns** (Clean Architecture, DDD)
- **ux-accessibility** (WCAG 2.1, ARIA)
- **data-modeling** (PostgreSQL schemas)

## Regras Aplicadas

- Rule-01: Security Isolation (Nenhum dado no client-side)
- Rule-06: Clean Architecture (Services separados de Routers)
- Rule-10: Test-First (TDD obrigatório)
```

---

### ❌ Antipadrão 3: Fases Rasas
```markdown
# Fase 2: Methods

## Abordagens
1. REST API
2. GraphQL

## Escolha
REST porque é mais simples.
```
**Problema**: Sem justificativa técnica, sem métricas, sem análise de trade-offs.

### ✅ Solução Verdent
```markdown
# Fase 2: Methods

## Comparação de Abordagens

### Opção A: REST API + OpenAPI
**Prós:**
- Tooling maduro (Swagger, Postman)
- Caching HTTP nativo (ETag, Last-Modified)
- Rate limiting por rota

**Contras:**
- Over-fetching em telas complexas
- Múltiplas requests para relações

**Métricas:**
- Latência P95: ~200ms (1 request)
- Payload médio: 5KB

---

### Opção B: GraphQL + Apollo
**Prós:**
- Fetch exato (resolver só o necessário)
- Batching automático via DataLoader
- Subscriptions para real-time

**Contras:**
- Complexidade de caching
- N+1 queries se mal implementado
- Rate limiting mais difícil

**Métricas:**
- Latência P95: ~180ms (1 request batched)
- Payload médio: 2KB

---

### Opção C: REST + BFF (Backend for Frontend)
**Prós:**
- Agregação de dados no backend
- Controle fino de caching
- Segurança reforçada

**Contras:**
- Duplicação de lógica
- Overhead de manutenção

**Métricas:**
- Latência P95: ~150ms (agregação interna)
- Payload médio: 3KB

---

## Escolha: Opção C (REST + BFF)

**Justificativa:**
- Redução de latência de 25% (200ms → 150ms)
- Payload 40% menor (5KB → 3KB)
- Segurança: Zero vazamento de lógica interna para frontend
- Escalabilidade: BFF pode ser replicado independentemente

**Trade-off Aceito:**
- Overhead de manutenção compensado pela segurança e performance
```

---

## 🧭 Navegação Rápida

### Para Desenvolvedores
```
1. Ler: docs/MANIFESTO.md (este arquivo)
2. Ler: docs/ARCHITECTURE.md (entender sistema)
3. Ler: docs/01_Planejamento/historia-XXX/fase-4-design.md (última fase)
4. Implementar seguindo Definition of Done (DoD)
```

### Para Agentes (Nova Sessão)
```
1. Ler: docs/MANIFESTO.md (situar-se)
2. Ler: docs/01_Planejamento/historia-XXX/SKILLS-CONSULTED.md (recuperar estado)
3. Ler: .agent/MANIFESTO.md (protocolo técnico)
4. Carregar apenas skills listadas em SKILLS-CONSULTED.md
5. Continuar da última fase não concluída
```

### Para Arquitetos (Revisão)
```
1. Ler: docs/MANIFESTO.md (estrutura)
2. Ler: docs/CHANGELOG.md (o que mudou)
3. Ler: docs/CHATLOG.md (decisões importantes)
4. Revisar: docs/01_Planejamento/historia-XXX/fase-3-architecture.md
5. Validar conformidade com .agent/rules.md
```

---

**Versão**: 2.0  
**Data**: 2026-02-04  
**Estado**: Ativo  
**Última Atualização**: Adicionado FAQ, fluxos práticos, checklist de validação e antipadrões