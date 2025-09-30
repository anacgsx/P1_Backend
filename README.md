```markdown
# Projeto P1 - Eventos de Domínio com Python e DDD

Este projeto implementa a entidade de domínio **Category** com **serialização** e **eventos de domínio**, seguindo conceitos de **Domain-Driven Design (DDD)**. O objetivo é demonstrar como capturar mudanças significativas em uma entidade e reagir a elas de forma desacoplada.

---

## Estrutura do Projeto

```

project/
│
├─ domain/
│   ├─ category.py           # Entidade Category com serialização e eventos
│   └─ category_events.py    # Eventos de domínio específicos de Category
│
├─ shared/
│   ├─ domain_event.py       # Classe base DomainEvent
│   └─ event_dispatcher.py   # Despachante de eventos síncrono
│
├─ application/
│   └─ event_handlers.py     # Handlers de eventos (log, notificação, etc.)
│
└─ main.py                   # Script interativo para testar a aplicação

````

---

## Funcionalidades

- **Category**
  - Criação, atualização, ativação/desativação
  - Validação do nome (`_validate_name`)
  - Serialização: `to_dict()`
  - Reconstrução: `from_dict(data)`
  - Registro de eventos de domínio (`_domain_events`)

- **Eventos de Domínio**
  - `CategoryCreated`
  - `CategoryUpdated`
  - `CategoryActivated`
  - `CategoryDeactivated`
  - Imutáveis (`frozen=True`) com `event_id` e `occurred_on`

- **Event Dispatcher**
  - Registra handlers e dispara eventos de forma síncrona
  - Handlers executam tarefas como logs, notificações e atualização de índices

- **Teste Interativo**
  - Menu para criar, listar, atualizar, ativar/desativar categorias
  - Serialização e reconstrução
  - Eventos exibidos em tempo real

---

## Como Rodar

### 1️⃣ Preparar o ambiente
Crie um ambiente virtual (opcional):

```bash
python -m venv venv
````

Ative o ambiente:

* **Windows:**

```bash
venv\Scripts\activate
```

* **Linux/Mac:**

```bash
source venv/bin/activate
```

> Nenhuma biblioteca externa é necessária; funciona com Python >= 3.10.

---

### 2️⃣ Executar o script

Dentro da pasta raiz do projeto, execute:

```bash
python main.py
```

Você verá o menu:

```
MENU DE CATEGORIAS
1 - Criar categoria
2 - Listar categorias
3 - Atualizar categoria
4 - Ativar/Desativar categoria
5 - Serializar categoria
6 - Sair
```

* **Criar categoria**: cria e dispara `CategoryCreated`.
* **Listar categorias**: exibe todas as categorias cadastradas.
* **Atualizar categoria**: altera nome/descrição, dispara `CategoryUpdated`.
* **Ativar/Desativar**: alterna status, dispara `CategoryActivated` ou `CategoryDeactivated`.
* **Serializar categoria**: exibe JSON e permite reconstrução.
* **Sair**: encerra o programa.

---

### 3️⃣ Observações

* Eventos são **imutáveis** (`frozen=True`).
* O dispatcher dispara eventos **depois da operação de domínio**.
* Em aplicações reais, o dispatcher poderia ser **assíncrono**.
* A serialização permite persistência simples ou troca de dados entre serviços.

```

---

