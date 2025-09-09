# FastAPI + MongoDB CRUD API

Este projeto é uma API RESTful para gerenciamento de usuários, construída com FastAPI, MongoDB (Motor) e Docker Compose.

## Como rodar o projeto

### Pré-requisitos
- Docker e Docker Compose instalados

### Passos
1. Clone este repositório ou copie os arquivos para uma pasta local.
2. No terminal, navegue até a pasta do projeto.
3. Execute o comando:
   ```powershell
   docker compose up --build
   ```
4. Aguarde até aparecer a mensagem de que o Uvicorn está rodando em `http://0.0.0.0:8000`.
5. Acesse a documentação interativa (Swagger):
   - [http://localhost:8000/docs](http://localhost:8000/docs)

## Endpoints principais
- `POST   /users`      → Criar usuário
- `GET    /users`      → Listar usuários (com filtros, paginação, busca)
- `GET    /users/{id}` → Buscar usuário por ID
- `PUT    /users/{id}` → Atualizar usuário
- `DELETE /users/{id}` → Remover usuário

## Exemplos de uso

### Criar usuário
```json
POST /users
{
  "name": "João",
  "email": "joao@email.com",
  "age": 30,
  "is_active": true
}
```

### Listar usuários com filtros
```
GET /users?q=jo&min_age=18&max_age=40&is_active=true&page=1&limit=10
```

## Observações
- O MongoDB é iniciado automaticamente pelo Docker Compose.
- O código está em `app/`.
- Para parar os serviços, use:
  ```powershell
  docker compose down
  ```

---

Se tiver dúvidas, consulte o código ou a documentação do Swagger.
