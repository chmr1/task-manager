# Data Modeling

## Propósito
Design eficiente de schemas de banco de dados para aplicações full-stack.

## Conteúdo Principal

### 1. Princípios de Modelagem
- Normalização (1NF, 2NF, 3NF)
- Denormalização estratégica
- Trade-offs performance vs. integrity
- Evolução de schemas

### 2. Relacional (PostgreSQL/MySQL)
- Relações (1:1, 1:N, N:M)
- Constraints (PRIMARY KEY, FOREIGN KEY, UNIQUE)
- Indexes (B-Tree, Hash, Composite)
- Views e Materialized Views

### 3. NoSQL Patterns
- Document Stores (MongoDB)
- Key-Value Stores (Redis)
- Column Family (Cassandra)
- Graph Databases (Neo4j)

### 4. Design de Tabelas
- Naming conventions
- Tipos de dados adequados
- Constraints necessárias
- Triggers quando apropriado

### 5. Performance
- Query optimization
- Index strategies
- Partitioning
- Sharding

### 6. Multi-tenancy
- Shared schema
- Separate schemas
- Separate databases
- Tenant isolation patterns

### 7. Auditing & Versioning
- Audit trails
- Soft deletes
- Row versioning
- Change data capture

### 8. Migrations
- Versioned migrations
- Rollback strategies
- Data transformation
- Zero-downtime deployment

### 9. Backup & Recovery
- Backup strategies
- Point-in-time recovery
- Disaster recovery
- Replication

### 10. Case Studies
- E-commerce schema
- Social media schema
- Analytics schema
- IoT data schema

### 11. Anti-patterns
- N+1 queries
- Missing indexes
- Over-normalization
- Under-normalization
- Circular dependencies

### 12. Checklist de Implementação
- [ ] Definir relações entre entidades
- [ ] Escolher tipos de dados adequados
- [ ] Adicionar indexes necessários
- [ ] Implementar constraints de integridade
- [ ] Criar migrations versionadas
- [ ] Documentar schema em README
- [ ] Configurar backups automáticos
