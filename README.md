# 🌟 Genesis - Framework de Desenvolvimento Orientado a Contexto

**Genesis** é um framework completo para desenvolvimento de projetos com IA, projetado para garantir a manutenção perfeita do contexto através de múltiplas sessões de chat e agentes especializados.

---

## 🚀 Início Rápido

### 1. Clone o Repositório
```bash
git clone https://github.com/seu-usuario/genesis seu-novo-projeto
cd seu-novo-projeto
```

### 2. **IMPORTANTE: Delete este README.md**
```bash
# Windows PowerShell
Remove-Item README.md

# Linux/Mac
rm README.md
```

### 3. Comece Pelo Manifesto
Após deletar este arquivo, inicie sua jornada em:
```
📍 docs/MANIFESTO.md
```

---

## 🎯 O Que É Genesis?

Genesis é um **sistema de gestão de contexto para IA** que elimina:
- ❌ Perda de contexto entre sessões
- ❌ Retrabalho e "recomeço do zero"
- ❌ Arquivos de planejamento rasos (100 linhas)
- ❌ Confusão sobre onde encontrar informações

E garante:
- ✅ Recuperação instantânea de estado via `SKILLS-CONSULTED.md`
- ✅ Planejamento profundo nível Enterprise (padrão Verdent: 300-600 linhas)
- ✅ Consumo sob demanda de habilidades técnicas (skills)
- ✅ Manutenção de contexto através do método BMAD (Business → Methods → Architecture → Design)

---

## 📂 Estrutura do Projeto

```
genesis/
├── .agent/                   # Orquestração técnica (COMO fazer)
│   ├── MANIFESTO.md          # Manual de operação do agente
│   ├── rules.md              # Índice de 15 regras técnicas
│   ├── rules/                # Regras individuais (consumo sob demanda)
│   ├── skills/               # Biblioteca de conhecimento modular
│   └── templates/            # Templates de histórias BMAD
│
└── docs/                     # Contexto do projeto (O QUÊ fazer)
    ├── MANIFESTO.md          # ⭐ COMECE AQUI
    ├── ARCHITECTURE.md       # Arquitetura do sistema
    ├── README.md             # Índice rápido
    ├── CHANGELOG.md          # Histórico de entregas
    ├── CHATLOG.md            # Decisões tomadas em chat
    ├── 01_Planejamento/      # Histórias de usuário (BMAD)
    ├── 02_Chat/              # Exportações de conversas
    ├── 03_Setup/             # Configurações de ambiente
    ├── 04_Troubleshooting/   # Base de conhecimento de erros
    └── 05_Arquivo/           # Arquivos obsoletos/temporários
```

---

## 🧠 Conceitos-Chave

### **Regra Zero (BMAD Orchestration)**
Toda implementação passa por 4 fases obrigatórias:
1. **Business**: Definir o KPI e problema real
2. **Methods**: Comparar 3+ abordagens técnicas
3. **Architecture**: Desenhar integração e componentes
4. **Design**: Detalhar código, testes e Definition of Done

### **Padrão Verdent (Profundidade Enterprise)**
- **Localização**: Sempre citar caminhos exatos (`src/services/auth.ts`)
- **Quantificação**: Usar métricas concretas (Timeout: 15000ms)
- **Visualização**: Diagramas Mermaid obrigatórios
- **Validação**: Mínimo de 8 casos de teste por funcionalidade

### **Consumo Sob Demanda**
O agente lê apenas:
- Headers/frontmatter das skills (economia de tokens)
- Regras específicas para a fase atual do BMAD
- Histórico via `SKILLS-CONSULTED.md` (memória de longo prazo)

---

## 🎓 Metodologia

Genesis combina três frameworks reconhecidos:
- **BMAD Method**: Metodologia completa de 4 fases
- **14 Regras LionLab**: Padrões Enterprise de segurança, performance e qualidade
- **Antigravity Skills**: 560+ skills reutilizáveis da comunidade

---

## 📖 Documentação

Após deletar este README, toda a navegação acontece via:

1. **`docs/MANIFESTO.md`** - Contexto e fluxo de trabalho
2. **`.agent/MANIFESTO.md`** - Protocolo técnico de execução
3. **`.agent/rules.md`** - Índice de regras (roteador de inteligência)
4. **`.agent/skills/README.md`** - Biblioteca de habilidades

---

## 💡 Princípio Genesis

> "Organize para que a IA não precise lembrar de tudo, mas saiba onde encontrar qualquer coisa."

A estrutura minimalista na raiz e a profundidade hierarquizada em `docs/` e `.agent/` garantem que o agente atue como um especialista focado, não como um generalista confuso.

---

## 🔄 Recuperação de Contexto

Quando você retorna após um reset de chat:
1. Agente lê `docs/MANIFESTO.md` (situa-se no projeto)
2. Agente lê `docs/01_Planejamento/historia-XXX/SKILLS-CONSULTED.md`
3. Agente carrega apenas as skills listadas (não tudo)
4. Agente continua de onde parou (sem retrabalho)

---

## 🚨 Lembrete Final

**DELETE ESTE README.md APÓS CLONAR O PROJETO**

Este arquivo existe apenas para apresentação no GitHub. Projetos clonados devem ser minimalistas na raiz.

Comece sua jornada em:
```
📍 docs/MANIFESTO.md
```

---

**Versão**: 1.0  
**Data**: 2026-02-04  
**Licença**: MIT  
**Mantenedor**: [Seu Nome/Organização]
