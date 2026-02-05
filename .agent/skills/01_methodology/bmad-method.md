# BMAD Method

## O que é?

BMAD = Business → Methods → Architecture → Design

Metodologia estruturada para análise de histórias antes de implementação.

## Fases

### Fase 1: Business (B)
**Entender o Problema**
- Qual é o problema de negócio?
- Quem são os stakeholders?
- Qual é o KPI/métrica de sucesso?
- Quais são os constraints (prazo, orçamento, técnicos)?

**Output**: `fase-1-business.md`

### Fase 2: Methods (M)
**Explorar Abordagens**
- Abordagem 1: Prós e contras
- Abordagem 2: Prós e contras
- Abordagem 3: Prós e contras
- Decisão: Qual escolhemos? Por quê?

**Output**: `fase-2-methods.md`

### Fase 3: Architecture (A)
**Design do Sistema**
- Componentes principais
- Integração com sistema existente
- APIs internas necessárias
- Data flow (entrada → processamento → saída)

**Output**: `fase-3-architecture.md`

### Fase 4: Design (D)
**Detalhes de Implementação**
- Estrutura de código (files/functions)
- Testes necessários (types, coverage)
- Docs esperadas (README, API docs)
- Checklist de validação

**Output**: `fase-4-design.md`

## Quando Usar?

- Sempre que uma Historia é planejada
- Antes de implementação começar
- Para validar que todo mundo entende o problema

## Agentes Responsáveis

- **@architect**: Fases 1, 2, 3 (B→M→A)
- **@ux-expert**: Fase 4 Design (D)
- **@dev**: Implementa conforme Fase 4

## Exemplo: Historia-006 (Telegram Stars)

Fase 1 (Business):

Problema: Permitir pagamentos em Telegram Stars

KPI: 1000 transações/dia, 99.9% uptime

Constraints: Usar Telegram Bot API, 2 semanas

Fase 2 (Methods):

Método A: Webhook direct (Cons: manual cleanup)

Método B: Queue-based (Cons: latência)

Decisão: Queue-based (melhor escalabilidade)

Fase 3 (Architecture):

Components: TelegramService, PaymentQueue, PaymentHandler

Integration: Existente user service + new wallet

API: POST /telegram/stars/callback

Fase 4 (Design):

Code: telegramService.ts, paymentQueue.ts, handlers/

Tests: Unit (service), Integration (flow)

Docs: API.md, TELEGRAM.md

## Checklist BMAD

- [ ] Fase 1 completa? Problema claro?
- [ ] Fase 2 completa? Decisão justificada?
- [ ] Fase 3 completa? Arquitetura clara?
- [ ] Fase 4 completa? Implementação definida?
- [ ] Tudo documentado em historia-XXX/?
- [ ] Todos na equipe entendem?
- [ ] Pronto para dev? ✅

Quando todos ✅, história está pronta para implementação!
