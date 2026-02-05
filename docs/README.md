# 📖 Documentação do Projeto - Genesis

**Início Rápido**: Leia `MANIFESTO.md` primeiro.

---

## 📂 Estrutura da Documentação

### 📜 Arquivos Principais
- **MANIFESTO.md** ⭐ - Norte do projeto (comece aqui!)
- **ARCHITECTURE.md** - Design técnico e decisões arquiteturais
- **CHANGELOG.md** - Histórico cronológico de entregas
- **CHATLOG.md** - Decisões importantes tomadas em conversas

### 📁 Pastas Organizadas
- **01_Planejamento/** - Histórias de usuário (método BMAD)
- **02_Chat/** - Exportações de conversas técnicas
- **03_Setup/** - Configurações de ambiente e deploy
- **04_Troubleshooting/** - Base de conhecimento de problemas e soluções
- **05_Arquivo/** - Arquivos obsoletos ou temporários (limpeza periódica)

---

## 🚀 Guia Rápido por Papel

### Para Desenvolvedores
```
1. Ler: MANIFESTO.md (entender estrutura)
2. Ler: ARCHITECTURE.md (entender sistema)
3. Navegar: 01_Planejamento/historia-XXX/fase-4-design.md
4. Implementar seguindo Definition of Done (DoD)
5. Atualizar: CHANGELOG.md após merge
```

### Para Agentes IA (Nova Sessão)
```
1. Ler: MANIFESTO.md (situar-se no projeto)
2. Ler: 01_Planejamento/historia-XXX/SKILLS-CONSULTED.md (recuperar estado)
3. Ler: .agent/MANIFESTO.md (protocolo técnico)
4. Carregar apenas skills listadas em SKILLS-CONSULTED.md
5. Continuar da última fase não concluída
```

### Para Arquitetos (Revisão)
```
1. Ler: MANIFESTO.md (estrutura)
2. Ler: CHANGELOG.md (o que mudou)
3. Ler: CHATLOG.md (decisões importantes)
4. Revisar: 01_Planejamento/historia-XXX/fase-3-architecture.md
5. Validar conformidade com .agent/rules.md
```

### Para Product Owners
```
1. Ler: MANIFESTO.md (visão geral)
2. Revisar: 01_Planejamento/historia-XXX/fase-1-business.md (contexto de negócio)
3. Validar: KPIs e métricas definidas
4. Acompanhar: CHANGELOG.md (entregas)
```

---

## 🎯 Fluxo de Trabalho (BMAD)

### Nova História
```
01_Planejamento/historia-XXX/
├── SKILLS-CONSULTED.md     (Fase 0: Skills ativadas)
├── fase-1-business.md       (300-400 linhas: Problema e KPI)
├── fase-2-methods.md        (250-350 linhas: 3+ abordagens comparadas)
├── fase-3-architecture.md   (400-600 linhas: Diagramas e componentes)
└── fase-4-design.md         (500-800 linhas: Código, testes e DoD)
```

### Checklist de Qualidade (Padrão Verdent)
- [ ] Caminhos de arquivo exatos citados
- [ ] Métricas quantificadas (não qualitativas)
- [ ] Diagramas Mermaid presentes
- [ ] Mínimo 8 casos de teste documentados
- [ ] Trade-offs explicados

---

## 📊 Métricas de Contexto

### Consumo de Tokens (Economia)
- **Manifesto**: ~2k tokens (leitura obrigatória)
- **Skills Headers**: ~100 tokens cada (leitura seletiva)
- **Skills Completas**: ~3k tokens cada (sob demanda)
- **Regras**: ~500 tokens cada (consumo seletivo)

### Profundidade Esperada (Padrão Verdent)
- **Fase 1 (Business)**: 300-400 linhas
- **Fase 2 (Methods)**: 250-350 linhas
- **Fase 3 (Architecture)**: 400-600 linhas
- **Fase 4 (Design)**: 500-800 linhas

---

## 🧭 Navegação Rápida

| Preciso de... | Onde encontrar |
|---------------|----------------|
| Visão geral do projeto | `MANIFESTO.md` |
| Arquitetura técnica | `ARCHITECTURE.md` |
| Histórias e planejamento | `01_Planejamento/` |
| Decisões importantes | `CHATLOG.md` |
| O que mudou | `CHANGELOG.md` |
| Problemas conhecidos | `04_Troubleshooting/` |
| Configurar ambiente | `03_Setup/` |
| Regras técnicas | `.agent/rules.md` |
| Habilidades disponíveis | `.agent/skills/README.md` |

---

## 🔄 Manutenção

### Limpeza Periódica (Mensal)
1. Revisar `05_Arquivo/` e deletar obsoletos
2. Arquivar conversas antigas de `02_Chat/`
3. Consolidar entradas duplicadas em `CHATLOG.md`
4. Atualizar métricas em `ARCHITECTURE.md`

### Atualização Contínua
- **CHATLOG.md**: Após decisões importantes
- **CHANGELOG.md**: Após merge de features
- **ARCHITECTURE.md**: Após mudanças estruturais
- **SKILLS-CONSULTED.md**: A cada nova história

---

## 💡 Princípio Genesis

> "Organize para que a IA não precise lembrar de tudo, mas saiba onde encontrar qualquer coisa."

A estrutura hierarquizada garante que agentes e desenvolvedores atuem como especialistas focados, não generalistas confusos.

---

**Versão**: 1.0  
**Data**: 2026-02-04  
**Mantenedor**: Equipe Genesis
