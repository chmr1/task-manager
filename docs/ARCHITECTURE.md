# 🏗️ Arquitetura do Sistema - [Nome do Projeto]

**Versão**: 1.0  
**Data**: 2026-02-04  
**Status**: [Em Desenvolvimento | Produção]  
**Stack**: [Ex: Node.js, TypeScript, PostgreSQL, Redis, React]

---

## 📋 Visão Geral

[Descreva em 3-5 parágrafos o propósito do sistema, sua arquitetura de alto nível e principais características técnicas]

**Objetivo Principal**: [Ex: Sistema de gerenciamento de autenticação multi-tenant com suporte a JWT e OAuth]

**Principais Funcionalidades**:
- [Funcionalidade 1]
- [Funcionalidade 2]
- [Funcionalidade 3]

---

## 🎯 Princípios Arquiteturais

### 1. Clean Architecture
- Separação clara entre camadas: Router → Service → Repository
- Dependências apontam para dentro (inversão de dependência)
- Lógica de negócio isolada de frameworks

### 2. Async First
- Todas as operações I/O são não bloqueantes
- Background tasks para processamento pesado
- Retry logic com exponential backoff

### 3. Security by Design
- Zero dados sensíveis no client-side
- Secrets em variáveis de ambiente (jamais no código)
- Multi-tenancy com isolamento obrigatório via `company_id`

### 4. Test-First
- Cobertura mínima de 80% em lógica de negócio
- TDD para features críticas
- Testes de integração para APIs

---

## 🏛️ Arquitetura de Camadas

```mermaid
graph TB
    subgraph "Frontend Layer"
        A[React/Next.js] --> B[API Client]
    end
    
    subgraph "API Gateway"
        B --> C[Load Balancer]
        C --> D[API Router]
    end
    
    subgraph "Application Layer"
        D --> E[Controllers]
        E --> F[Services]
        F --> G[Repositories]
    end
    
    subgraph "Data Layer"
        G --> H[(PostgreSQL)]
        F --> I[(Redis Cache)]
    end
    
    subgraph "External Services"
        F --> J[OpenRouter API]
        F --> K[Telegram Bot API]
    end
    
    style A fill:#e1f5ff
    style H fill:#ffe1e1
    style I fill:#fff4e1
    style J fill:#e1ffe1
    style K fill:#e1ffe1
```

---

## 📦 Estrutura de Diretórios

```
project-root/
├── src/
│   ├── adapters/          # Integrações externas (OpenRouter, Telegram, etc.)
│   ├── config/            # Configurações e variáveis de ambiente
│   ├── controllers/       # Controllers/Routers (entrada HTTP)
│   ├── middleware/        # Middlewares (auth, rate limiting, logging)
│   ├── models/            # Modelos de dados (Prisma/TypeORM)
│   ├── repositories/      # Acesso a dados (abstração do DB)
│   ├── services/          # Lógica de negócio
│   ├── types/             # Tipos TypeScript compartilhados
│   ├── utils/             # Utilitários (logger, validators, etc.)
│   └── index.ts           # Entry point da aplicação
│
├── tests/
│   ├── unit/              # Testes unitários
│   ├── integration/       # Testes de integração
│   └── e2e/               # Testes end-to-end
│
├── docs/                  # Documentação do projeto (Genesis)
├── .agent/                # Orquestração de IA (Genesis)
├── .env.example           # Exemplo de variáveis de ambiente
├── tsconfig.json
├── package.json
└── README.md
```

---

## 🔐 Camada de Segurança

### Autenticação
- **Método**: JWT com refresh tokens
- **Storage**: Access token (httpOnly cookie), Refresh token (Redis)
- **Expiração**: Access 15min, Refresh 7 dias
- **Revogação**: Blacklist em Redis

### Autorização
- **Modelo**: RBAC (Role-Based Access Control)
- **Roles**: `admin`, `manager`, `user`
- **Permissions**: Definidas por role em JSON Schema

### Multi-Tenancy
- **Isolamento**: Obrigatório via `company_id` em todas as queries
- **Middleware**: `tenantIsolationMiddleware` verifica company_id em todas as requests
- **Database**: Row-Level Security (RLS) no PostgreSQL

---

## 🗄️ Modelo de Dados

### Entidades Principais

#### Users
```typescript
interface User {
  id: string;              // UUID
  email: string;           // Unique
  password_hash: string;   // bcrypt hash
  role: 'admin' | 'manager' | 'user';
  company_id: string;      // FK: companies
  created_at: Date;
  updated_at: Date;
}
```

#### Companies (Multi-tenant)
```typescript
interface Company {
  id: string;              // UUID
  name: string;
  domain: string;          // Unique
  settings: JSON;          // Configurações específicas
  created_at: Date;
}
```

---

## 🔄 Fluxos de Dados

### Fluxo de Autenticação

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Router
    participant S as AuthService
    participant DB as PostgreSQL
    participant RD as Redis

    C->>R: POST /auth/login (email, password)
    R->>S: authenticate(credentials)
    S->>DB: SELECT * FROM users WHERE email = ?
    DB-->>S: User data
    S->>S: bcrypt.compare(password, hash)
    S->>S: jwt.sign(payload, secret)
    S->>RD: SET refresh_token (7 days TTL)
    S-->>R: { access_token, refresh_token }
    R-->>C: Set-Cookie: access_token (httpOnly)
```

---

## ⚡ Performance

### Caching Strategy
- **Layer 1**: Redis (dados frequentes, TTL 5-15min)
- **Layer 2**: PostgreSQL prepared statements
- **Layer 3**: CDN para assets estáticos

### Rate Limiting
- **Global**: 1000 req/min por IP
- **Por Usuário**: 100 req/min por user_id
- **Algoritmo**: Token Bucket com Redis

### Timeouts
- **Database**: 15000ms (15s)
- **External APIs**: 10000ms (10s)
- **Background Jobs**: 300000ms (5min)

---

## 🚨 Tratamento de Erros

### Estrutura Padrão de Erro

```typescript
interface ErrorResponse {
  error: {
    code: string;           // Ex: 'AUTH_INVALID_TOKEN'
    message: string;        // User-friendly message
    details?: any;          // Contexto adicional (dev only)
    correlation_id: string; // Para rastreamento
  }
}
```

### Logging
- **Level**: `info`, `warn`, `error`, `debug`
- **Transport**: Winston → CloudWatch / File
- **Structured**: JSON com correlation_id em todas as entradas

---

## 🧪 Estratégia de Testes

### Pirâmide de Testes
```
         /\
        /  \  E2E (10%)
       /____\
      /      \ Integration (30%)
     /________\
    /          \ Unit (60%)
   /____________\
```

### Cobertura Mínima
- **Lógica de Negócio**: 90%
- **Controllers**: 70%
- **Utils/Helpers**: 80%
- **Overall**: 80%

---

## 📊 Monitoramento e Observabilidade

### Métricas Coletadas
- **Performance**: Latência P50, P95, P99
- **Disponibilidade**: Uptime, health checks
- **Negócio**: Requisições/min, usuários ativos, erros

### Alertas
- **Crítico**: Latência P95 > 500ms, Error rate > 1%
- **Warning**: Latência P95 > 300ms, Error rate > 0.5%

---

## 🚀 Deploy e Infraestrutura

### Ambientes
- **Development**: Local + Docker Compose
- **Staging**: AWS ECS (containers)
- **Production**: AWS ECS + RDS + ElastiCache

### CI/CD Pipeline
```mermaid
graph LR
    A[Git Push] --> B[GitHub Actions]
    B --> C{Tests Pass?}
    C -->|Yes| D[Build Docker Image]
    C -->|No| E[Notify Team]
    D --> F[Push to ECR]
    F --> G{Branch?}
    G -->|main| H[Deploy to Prod]
    G -->|develop| I[Deploy to Staging]
```

---

## 📚 Decisões Arquiteturais (ADRs)

### ADR-001: Escolha de JWT sobre Session Cookies
**Data**: 2026-02-04  
**Status**: Aceito  
**Contexto**: Sistema precisa escalar horizontalmente sem sticky sessions  
**Decisão**: JWT com refresh tokens em Redis  
**Consequências**: Requer gerenciamento de blacklist, mas permite stateless scaling

---

## 🔗 Dependências Externas

| Serviço | Propósito | SLA | Fallback |
|---------|-----------|-----|----------|
| OpenRouter API | Roteamento de LLMs | 99.9% | Cache de respostas + retry 3x |
| PostgreSQL | Database principal | 99.95% | Read replicas |
| Redis | Cache + Sessions | 99.9% | Degradação graceful (sem cache) |

---

**Última Atualização**: 2026-02-04  
**Responsável**: [Nome do Arquiteto]
