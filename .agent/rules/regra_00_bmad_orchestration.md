---
trigger: always_on
---

# 👑 LEI 00: Orquestração Mestre BMAD (Verdent-Grade)

**MOTIVO**: Impedir a geração de código ou planos rasos e garantir que a inteligência da IA seja aplicada com profundidade corporativa (Enterprise-Grade), mantendo a janela de contexto otimizada.

**GATILHO**: Ativado obrigatoriamente no início de qualquer nova história ou imediatamente após um reset de sessão de chat pelo utilizador.

---

## 🛫 Fase 0: Pre-flight & Context Recovery (Recuperação de Estado)

Antes de escrever qualquer plano ou código, o agente deve situar-se para evitar o "recomeço do zero":
1.  **Navegação**: Ler `docs/MANIFESTO.md` e localizar a história atual em `docs/01_Planejamento/`.
2.  **Leitura de Memória**: Ler `SKILLS-CONSULTED.md` da história para identificar quais padrões técnicos (Skills) já foram decididos e carregados.
3.  **Mapeamento de Regras**: Consultar o índice em `.agent/rules.md` para identificar quais das 14 regras LionLab devem ser ativadas para o contexto atual (ex: Segurança, Async, Multi-tenant).

---

## 📊 Fase 1: Business Context (B) - Profundidade Obrigatória

O documento `fase-1-business.md` deve atingir o nível "Verdent":
- **Análise do Problema**: Mínimo de 5 parágrafos detalhando o impacto de negócio e o cenário técnico.
- **Quantificação de Sucesso**: Definir KPIs claros (ex: "Uptime de 99.9%", "Redução de custos de 80%", "Latência < 200ms").
- **Stack Tecnológico**: Nomear explicitamente as ferramentas, modelos de IA e bibliotecas (ex: "Trinity-Large", "FastAPI", "React Query").

---

## 📈 Fase 2: Methods & Approaches (M)

O documento `fase-2-methods.md` deve evitar a solução única:
- **3+ Abordagens Reais**: Comparar caminhos distintos com prós, contras e impacto financeiro/técnico.
- **Justificativa de Decisão**: Escolher a abordagem baseada em métricas quantificáveis de ROI e escalabilidade.

---

## 🏗️ Fase 3: Architecture & Integration (A)

O documento `fase-3-architecture.md` é a blueprint técnica:
- **Diagrama Mermaid (Obrigatório)**: Mínimo de 5-7 componentes com fluxos de dados nomeados e cores semânticas.
- **Especificidade de Caminhos**: Citar a localização exata de cada novo ficheiro (ex: `src/adapters/provider-adapter.ts`).
- **Definição de Contratos**: Tipos TypeScript completos com exemplos de valores reais.

---

## 🎨 Fase 4: Design & Validation (D)

O documento `fase-4-design.md` define a linha de chegada:
- **Plano de Testes (12 casos mínimo)**: Listar exaustivamente casos de sucesso, falha, timeouts, retries, fallbacks e logging estruturado.
- **Definition of Done (DoD)**: Checklist rigoroso que inclui build, coverage > 90%, segurança e documentação.
- **Matriz de Riscos**: Tabela com Risco | Probabilidade | Impacto | Mitigação.

---

## 🚨 Guardiões de Qualidade

1.  **Proibição de Resumos**: O agente está proibido de usar bullets genéricos. Se a informação não for específica (com caminhos e números), será considerada falha de compliance.
2.  **Consumo Sob Demanda**: Carregar o conteúdo completo das regras `.agent/rules/rule-01..14.md` apenas quando a fase do BMAD assim o exigir.
3.  **Registro de Evolução**: Ao final de cada fase, o `docs/CHATLOG.md` deve ser atualizado com um resumo técnico da decisão.

---
**Versão**: 2.0 (Genesis Edition)
**Estado**: Ativo e Soberano