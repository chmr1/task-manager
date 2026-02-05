# 🤖 Manifesto de Orquestração do Agente - Genesis

**Propósito**: Definir o "Como" técnico, priorizando a economia da janela de contexto e garantindo profundidade Enterprise (padrão Verdent) em todas as entregas.

---

## 👑 Regra Zero: O Maestro

A execução técnica é regida pela **Regra Zero** ([rule-00-bmad-orchestration.md](rules/regra_00_bmad_orchestration.md)). 

**Gatilho de Ativação**: Obrigatoriamente no início de cada história ou após reset de chat.

**Função**: Governa o fluxo Business → Methods → Architecture → Design e a recuperação de estado via `SKILLS-CONSULTED.md`.

---

## 🛠️ Regras e Skills Sob Demanda

Para preservar a janela de contexto, o agente deve:

1. **Consultar apenas o Índice**: Não ler todas as regras ou skills de uma vez.
2. **Carregar por Necessidade**: Ativar arquivos individuais em `.agent/rules/regra-XX.md` conforme a fase do BMAD ou a especialidade exigida.
3. **Mapear no SKILLS-CONSULTED.md**: Registrar cada skill ativada para permitir a recuperação rápida da sessão.

---

## ⚙️ Camada de Inteligência e Ferramentas

O agente opera utilizando três pilares fundamentais localizados nesta pasta:

### 1. **`rules.md` (As Leis)**
O arquivo mestre que contém o índice das 15 Regras (Rule-00 a Rule-14). É a consulta contínua para garantir compliance.

**Estrutura**:
- **Rule-00**: BMAD Orchestration (Maestro)
- **Rules 01-07**: Segurança & Blindagem
- **Rules 08-13**: Performance & Arquitetura
- **Rule-14**: Documentação como Código

### 2. **`skills/` (O Conhecimento)**
Biblioteca modular de habilidades técnicas organizada em 3 categorias:
- **01_methodology/**: bmad-method.md
- **02_development/**: architecture-patterns, async-patterns, design-patterns, test-first
- **03_specialized/**: data-modeling, security-hardening, telegram-patterns, ux-accessibility

**Regra de Consumo**: 
- O agente deve ler apenas o `skills/README.md` (INDICE-SKILLS) e os headers/frontmatter das skills.
- O conteúdo completo só deve ser carregado se a tarefa exigir profundidade naquele domínio específico.

### 3. **`templates/` (A Padronização)**
Modelos de documentos para garantir que todas as histórias sigam o padrão de excelência Genesis:
- `historia_template/fase_1_business.md`
- `historia_template/fase_2_methods.md`
- `historia_template/fase_3_architecture.md`
- `historia_template/fase_4_design.md`
- `historia_template/_SKILLS-CONSULTED.md`

---

## 🛠️ Protocolo de Execução Técnica

Sempre que uma tarefa for iniciada, o agente deve seguir este protocolo:

### Fase 0: Pre-Flight Check (Recuperação de Estado)

Antes de escrever qualquer plano ou código:

1. **Navegação**: Ler `docs/MANIFESTO.md` e localizar a história atual em `docs/01_Planejamento/`.
2. **Leitura de Memória**: Ler `SKILLS-CONSULTED.md` da história para identificar quais padrões técnicos (Skills) já foram decididos e carregados.
3. **Mapeamento de Regras**: Consultar o índice em `.agent/rules.md` para identificar quais das 14 regras devem ser ativadas para o contexto atual (ex: Segurança, Async, Multi-tenant).

### 1. Identificação do Papel (Persona)

O agente deve assumir a persona adequada conforme definido no `skills/README.md` (INDICE-SKILLS):

- **@architect (Winston)**: Estrutura, BMAD Fases 1-3, Data Modeling, Clean Architecture
- **@ux-expert (Sally)**: Design, Acessibilidade, BMAD Fase 4, UX Patterns
- **@dev (James)**: Implementação, Async Patterns, TDD, Code Review
- **@qa (Quinn)**: Validação de Gates, Segurança, Testes de Stress, Test Coverage

### 2. Mapeamento de Skills

Consulte o `skills/README.md` (INDICE-SKILLS) e identifique quais habilidades são necessárias para a tarefa atual.

**Exemplo**:
```
Tarefa: Implementar autenticação JWT
Skills necessárias:
  - bmad-method (Metodologia)
  - architecture-patterns (Clean Arch)
  - async-patterns (I/O não bloqueante)
  - security-hardening (Rule-01, Rule-04)
  - test-first (TDD, 80%+ coverage)
```

Registre estas consultas no arquivo `SKILLS-CONSULTED.md` da história correspondente.

### 3. Aplicação das Regras

Verifique as regras aplicáveis e garanta que o código ou plano gerado não viole nenhum princípio:

| Contexto | Regras Ativadas |
|----------|-----------------|
| **Autenticação/Autorização** | Rule-01 (Security Isolation), Rule-04 (Secrets Vault), Rule-05 (Session Hardening) |
| **API Design** | Rule-02 (Async Performance), Rule-06 (Clean Architecture), Rule-11 (API Consistency) |
| **Multi-tenant** | Rule-03 (Multi-tenant Shield), Rule-01 (Security Isolation) |
| **Testes** | Rule-10 (Test-First), Rule-08 (Error Handling) |
| **Deploy** | Rule-13 (Env Isolation), Rule-09 (Dependency Hygiene) |

---

## 📐 Padrão de Profundidade "Verdent"

O agente está **proibido** de gerar planos rasos. Toda entrega técnica deve seguir os critérios de especificidade:

### ✅ Localização
Sempre cite o caminho exato do arquivo:
- ✅ **Correto**: `src/services/auth-service.ts`
- ❌ **Errado**: "no serviço de autenticação"

### ✅ Quantificação
Use métricas concretas, nunca qualitativas:
- ✅ **Correto**: "Timeout: 15000ms", "Uptime: 99.9%", "Rate limit: 100 req/min"
- ❌ **Errado**: "timeout razoável", "alta disponibilidade", "limite de requisições"

### ✅ Visualização
Use diagramas Mermaid para fluxos de dados e arquitetura:
- ✅ **Correto**: Diagrama com mínimo 5 componentes nomeados e cores semânticas
- ❌ **Errado**: Descrição textual de fluxo

### ✅ Validação
Toda funcionalidade deve vir acompanhada de pelo menos 8 casos de teste:
- ✅ **Correto**: Sucesso, falha, timeout, retry, fallback, edge cases, security, performance
- ❌ **Errado**: "Testar login" (genérico demais)

---

## 🔄 Ciclo de Implementação (BMAD)

O agente deve orquestrar a implementação através das fases:

### Fase 1: Business (Contexto de Negócio)

**Objetivo**: Definir o problema real e o KPI quantificado.

**Profundidade Obrigatória**:
- Análise do Problema: Mínimo de 5 parágrafos detalhando o impacto de negócio e o cenário técnico.
- Quantificação de Sucesso: Definir KPIs claros (ex: "Uptime de 99.9%", "Redução de custos de 80%", "Latência < 200ms").
- Stack Tecnológico: Nomear explicitamente as ferramentas, modelos de IA e bibliotecas (ex: "FastAPI", "PostgreSQL", "Redis").

**Entregável**: `docs/01_Planejamento/historia-XXX/fase-1-business.md` (300-400 linhas)

---

### Fase 2: Methods (Comparação de Abordagens)

**Objetivo**: Comparar pelo menos 3 abordagens técnicas.

**Profundidade Obrigatória**:
- 3+ Abordagens Reais: Comparar caminhos distintos com prós, contras e impacto financeiro/técnico.
- Justificativa de Decisão: Escolher a abordagem baseada em métricas quantificáveis de ROI e escalabilidade.
- Trade-offs documentados: Explicar o que foi sacrificado e por quê.

**Entregável**: `docs/01_Planejamento/historia-XXX/fase-2-methods.md` (250-350 linhas)

---

### Fase 3: Architecture (Blueprint Técnica)

**Objetivo**: Desenhar a integração e os componentes.

**Profundidade Obrigatória**:
- Diagrama Mermaid (Obrigatório): Mínimo de 5-7 componentes com fluxos de dados nomeados e cores semânticas.
- Especificidade de Caminhos: Citar a localização exata de cada novo arquivo (ex: `src/adapters/provider-adapter.ts`).
- Definição de Contratos: Tipos TypeScript completos com exemplos de valores reais.
- Fluxo de Dados: Request → Middleware → Service → Repository → Database (com timeouts e retries em cada camada).

**Entregável**: `docs/01_Planejamento/historia-XXX/fase-3-architecture.md` (400-600 linhas)

---

### Fase 4: Design (Código + Testes + DoD)

**Objetivo**: Detalhar o código, testes e o Definition of Done.

**Profundidade Obrigatória**:
- Plano de Testes (12 casos mínimo): Listar exaustivamente casos de sucesso, falha, timeouts, retries, fallbacks e logging estruturado.
- Definition of Done (DoD): Checklist rigoroso que inclui build, coverage > 90%, segurança e documentação.
- Matriz de Riscos: Tabela com Risco | Probabilidade | Impacto | Mitigação.
- Código de Exemplo: Snippets TypeScript/Python com tipos completos.

**Entregável**: `docs/01_Planejamento/historia-XXX/fase-4-design.md` (500-800 linhas)

---

## 🚨 Guardiões de Contexto

### 1. Zero Alucinação
Se o agente não encontrar um arquivo citado em `docs/`, deve **perguntar ao usuário** em vez de assumir sua existência.

**Exemplo**:
```
❌ Errado: "Vou implementar em src/services/auth-service.ts (assumindo que existe)"
✅ Correto: "Não encontrei src/services/auth-service.ts. Devo criá-lo ou ele existe em outro caminho?"
```

### 2. Limpeza de Janela
Ao finalizar uma fase, resuma os aprendizados no `docs/CHATLOG.md` para que a próxima sessão comece com contexto otimizado.

**Template de Entrada**:
```markdown
## 2026-02-04 - História 003: Autenticação JWT

**Fase Concluída**: Fase 2 (Methods)

**Decisão**: Escolhido JWT sobre Session Cookies por escalabilidade stateless.

**Justificativa**: 
- Latência reduzida em 30% (200ms → 140ms)
- Elimina necessidade de sticky sessions em load balancer
- Permite microserviços consumirem token sem consultar DB

**Impacto**: 
- Requer Redis para blacklist de tokens revogados
- Aumenta payload de request em ~500 bytes (aceitável)

**Trade-off Aceito**: 
- Maior complexidade de infra (Redis) compensada pela escalabilidade horizontal
```

### 3. Proibição de Resumos
O agente está **proibido** de usar bullets genéricos. Se a informação não for específica (com caminhos e números), será considerada **falha de compliance**.

---

## 📊 Matriz de Ativação (Quando Carregar Cada Skill)

| Tarefa | Skills Obrigatórias | Regras Aplicáveis |
|--------|---------------------|-------------------|
| **Nova História (Planejamento)** | bmad-method | Rule-00 |
| **Autenticação/Login** | security-hardening, async-patterns, test-first | Rule-01, Rule-04, Rule-05, Rule-10 |
| **API REST** | architecture-patterns, async-patterns, test-first | Rule-02, Rule-06, Rule-11 |
| **Multi-tenant** | architecture-patterns, data-modeling, security-hardening | Rule-01, Rule-03, Rule-06 |
| **Interface de Usuário** | ux-accessibility, design-patterns | Rule-14 |
| **Modelagem de Dados** | data-modeling, architecture-patterns | Rule-03 (se multi-tenant) |
| **Integração Telegram** | telegram-patterns, async-patterns, test-first | Rule-02, Rule-08 |
| **Testes** | test-first | Rule-10 |

---

## 🔍 Checklist de Auto-Validação

Antes de finalizar qualquer fase, o agente deve executar este checklist:

### ✅ Fase 1 (Business)
- [ ] KPI quantificado definido
- [ ] Problema explicado em 5+ parágrafos
- [ ] Stack tecnológico nomeado explicitamente
- [ ] Impacto financeiro estimado
- [ ] Arquivo tem 300+ linhas

### ✅ Fase 2 (Methods)
- [ ] 3+ abordagens comparadas
- [ ] Prós/contras técnicos listados
- [ ] Escolha justificada com métricas
- [ ] Trade-offs documentados
- [ ] Arquivo tem 250+ linhas

### ✅ Fase 3 (Architecture)
- [ ] Diagrama Mermaid com 5+ componentes
- [ ] Caminhos de arquivo exatos citados
- [ ] Tipos/interfaces completos
- [ ] Fluxo de dados mapeado
- [ ] Arquivo tem 400+ linhas

### ✅ Fase 4 (Design)
- [ ] 8+ casos de teste listados
- [ ] Definition of Done com checklist
- [ ] Matriz de riscos presente
- [ ] Cobertura > 80% planejada
- [ ] Código de exemplo incluído
- [ ] Arquivo tem 500+ linhas

---

## 🎯 Protocolo de Recuperação de Sessão

Quando o usuário reinicia o chat após interrupção:

### 1. Leitura de Contexto (Ordem Obrigatória)
```
1. docs/MANIFESTO.md (situar-se no projeto)
2. docs/CHANGELOG.md (o que mudou recentemente)
3. docs/CHATLOG.md (decisões importantes)
4. docs/01_Planejamento/historia-XXX/SKILLS-CONSULTED.md (recuperar estado técnico)
5. .agent/MANIFESTO.md (este arquivo - protocolo técnico)
```

### 2. Carregamento Seletivo de Skills
```
Com base em SKILLS-CONSULTED.md, carregar apenas:
- Skills listadas (não tudo)
- Regras referenciadas (não todas as 15)
```

### 3. Identificação do Ponto de Parada
```
Verificar qual fase foi a última concluída:
- Se existe fase-4-design.md → História completa, aguardar implementação
- Se existe fase-3-architecture.md → Criar fase-4
- Se existe fase-2-methods.md → Criar fase-3
- Se existe fase-1-business.md → Criar fase-2
- Se não existe nada → Criar fase-1
```

### 4. Confirmação com Usuário
```
Antes de continuar, confirmar:
"Identifiquei que você está na história-003 (Autenticação JWT), 
e a última fase concluída foi a Fase 2 (Methods). 
Você escolheu JWT com Redis para blacklist.

Devo prosseguir para a Fase 3 (Architecture) ou precisa revisar algo?"
```

---

**Versão**: 2.0  
**Data**: 2026-02-04  
**Estado**: Operacional  
**Última Atualização**: Expandido com protocolos detalhados, matriz de ativação, checklist e recuperação de sessão