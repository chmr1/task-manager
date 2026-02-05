# Test-First Development (TDD)

## O que é?

TDD = Red → Green → Refactor

1. **Red**: Escrever teste que falha
2. **Green**: Escrever código mínimo para passar
3. **Refactor**: Melhorar sem quebrar testes

## Por que?

- Código mais testável desde o início
- Menos bugs em produção
- Documentação viva (testes mostram uso)
- Refactoring confiante

## Tipos de Testes

### Unit Tests
- Testam uma função isolada
- Mock dependencies
- Esperado: 70-80% do código

// test/userService.test.js
describe('UserService', () => {
  it('should create user with valid data', async () => {
    const user = await userService.create({
      email: 'test@example.com',
      name: 'Test User'
    });
    expect(user.id).toBeDefined();
    expect(user.email).toBe('test@example.com');
  });
});

Integration Tests
Testam componentes trabalhando juntos

Podem usar DB de teste

Esperado: 15-20% do código

describe('User Creation Flow', () => {
  it('should create user and send welcome email', async () => {
    const user = await createUserFlow('test@example.com');
    expect(emailSender.sent).toHaveBeenCalled();
  });
});

E2E Tests
Testam fluxo completo do usuário

Usam browser/app real

Esperado: 5-10% do código

describe('User Registration', () => {
  it('should complete registration flow', async () => {
    await page.goto('/register');
    await page.type('[name=email]', 'test@example.com');
    await page.click('button[type=submit]');
    await page.waitForNavigation();
    expect(page.url()).toContain('/dashboard');
  });
});

Coverage Targets
Overall: 80%+

Critical functions: 100%

Controllers: 50-70%

Utils: 100%

Test Structure

// ✅ Good
describe('PaymentService', () => {
  let paymentService;
  let mockDB;

  beforeEach(() => {
    mockDB = createMockDB();
    paymentService = new PaymentService(mockDB);
  });

  describe('processPayment', () => {
    it('should charge card when amount is valid', async () => {
      // Arrange
      const payment = { amount: 100, cardId: '123' };
      
      // Act
      const result = await paymentService.process(payment);
      
      // Assert
      expect(result.status).toBe('SUCCESS');
      expect(mockDB.charge).toHaveBeenCalledWith(100, '123');
    });

    it('should reject payment when amount is invalid', async () => {
      const payment = { amount: -100, cardId: '123' };
      await expect(paymentService.process(payment))
        .rejects.toThrow('Invalid amount');
    });
  });
});

Mocking Essentials

// Mock external services
jest.mock('./telegramAPI', () => ({
  sendMessage: jest.fn().mockResolvedValue({ id: '123' })
}));

// Mock database
const mockDB = {
  save: jest.fn().mockResolvedValue({ id: 1 }),
  find: jest.fn().mockResolvedValue([])
};

// Spy on functions
const saveSpy = jest.spyOn(service, 'save');
expect(saveSpy).toHaveBeenCalledWith(data);

Running Tests

# All tests
npm test

# Specific file
npm test userService.test.js

# Coverage
npm test -- --coverage

# Watch mode
npm test -- --watch

Checklist
 Test written before code?

 All happy paths covered?

 Error cases tested?

 80%+ coverage achieved?

 Tests are readable?

 No flaky tests?
 
