# Architecture Patterns

## Design Patterns Comuns

### Layered Architecture (Recomendado para maioria)

┌─────────────────────┐
│ Presentation Layer │ (Controllers, Views)
├─────────────────────┤
│ Business Layer │ (Services, Business Logic)
├─────────────────────┤
│ Persistence Layer │ (Repositories, ORM)
├─────────────────────┤
│ Database Layer │ (SQL, No SQL)
└─────────────────────┘


**Quando usar**: 90% dos projetos  
**Pros**: Simples, escalável, testável  
**Contras**: Pode levar a "fat controllers"

### Microservices
**Quando usar**: Multi-domain projects, independent scaling  
**Pros**: Escalabilidade, independência, resiliência  
**Contras**: Complexidade, distributed debugging

### CQRS (Command Query Responsibility Segregation)
**Quando usar**: Read-heavy applications, event sourcing  
**Pros**: Performance, scaling reads independentemente  
**Contras**: Eventual consistency, complexidade

## Clean Code Principles

### DRY (Don't Repeat Yourself)

// ❌ WRONG
function getUserName(id) { return db.query(...); }
function getAdminName(id) { return db.query(...); }

// ✅ RIGHT
function getName(id, role) { return db.query(...); }

KISS (Keep It Simple, Stupid)

// ❌ WRONG - Over-engineered
class PaymentProcessor { /* 500 lines */ }

// ✅ RIGHT - Simple, focused
class PaymentProcessor { /* 50 lines */ }

SOLID Principles
Single Responsibility: Uma classe = uma razão para mudar

Open/Closed: Aberta para extensão, fechada para modificação

Liskov Substitution: Subclasses podem substituir classes base

Interface Segregation: Classes client-specific, não genéricas

Dependency Inversion: Dependa de abstrações, não implementações

Multi-tenant Architecture

// Validar company_id em TODA query
const getUsersByCompany = async (userId, companyId) => {
  return db.query(
    'SELECT * FROM users WHERE id = ? AND company_id = ?',
    [userId, companyId]
  );
};

Critical: Sem validação = data leak!

API Design
RESTful Conventions
GET /users - List

POST /users - Create

GET /users/:id - Retrieve

PUT /users/:id - Update

DELETE /users/:id - Delete

Pagination

GET /users?page=1&limit=20
Response:
{
  "data": [...],
  "meta": {
    "total": 500,
    "page": 1,
    "limit": 20,
    "pages": 25
  }
}

Error Handling

{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "User email is invalid",
    "details": { "field": "email" }
  }
}

Database Design
Indexing Strategy
Index on foreign keys

Index on frequently filtered columns

Composite indexes for common joins

Avoid over-indexing (write performance)

Normalization vs Denormalization
Normalize for: Data integrity, storage efficiency

Denormalize for: Read performance, specific queries

Connection Pooling
Reuse connections

Set pool size based on concurrency

Monitor pool usage

When to Use Each Pattern
Scenario	Pattern	Why
Startup, MVP	Layered	Simple, fast to build
Growing product	Layered + Modules	Organized, scalable
Multiple domains	Microservices	Independent scaling
Read-heavy	CQRS	Performance
Real-time	Event-driven	Responsiveness

Vamos Usar
Escolha Layered + DRY + SOLID para maioria dos casos.