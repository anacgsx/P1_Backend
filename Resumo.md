## Resumo - P1 - Parte 2

### @staticmethod:

- Método que não depende da instância da classe.

- Usado para funções utilitárias ou validação de dados dentro da classe.

- Exemplo: _validate_name em Category.

### Dataclasses:

- Simplificam a criação de classes Python.

- Geram automaticamente init, repr, eq, etc.

- Permitem campos default, imutáveis (frozen=True) e somente keyword (kw_only=True).

### Eventos de Domínio (Domain Events):

- Representam algo significativo que aconteceu no sistema.

- Capturam mudanças de estado em uma entidade ou agregado.

- Benefícios:

  - Desacoplamento

  - Separação de preocupações

  - Auditabilidade

  - Facilita comunicação assíncrona entre serviços

### Decoradores:

- Modificam comportamento de métodos ou funções.

- Exemplos: @dataclass, @staticmethod, @classmethod

### DDD (Domain-Driven Design):

- Abordagem de design que foca na lógica de negócio.

- Entidades e agregados modelam conceitos do domínio.

- Eventos de domínio ajudam a reagir a mudanças de forma desacoplada e consistente.