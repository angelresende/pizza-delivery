# pizza-delivery

# Curso de FastAPI - Construindo uma REST API completa com Python (Backend)

Este repositório contém o material e o código desenvolvido durante o curso de FastAPI da Hashtag Programação, que ensina como construir uma REST API completa utilizando Python. O curso aborda a criação de um backend do zero para um sistema de delivery de pizzaria, incorporando as melhores práticas e funcionalidades essenciais.

## Conteúdo

* **Fundamentos do FastAPI:** Como o FastAPI funciona para construir APIs rápidas e eficientes.
* **Estrutura de Projeto:** Procurei manter a estrutura próxima com a do Laravel, com a qual me sinto mais confortável.
* **Criação de Endpoints:** Desenvolvimento de rotas para diferentes funcionalidades, como autenticação (signup, signin) e gerenciamento de pedidos (orders).
* **Integração com Banco de Dados:** Utilizi o MySQL no Docker.
* **Autenticação JWT:** Implementação de um sistema de autenticação seguro usando JSON Web Tokens (JWT) com `python-jose` e `cryptography` para tokens de acesso e refresh.
* **Criptografia de Senhas:** Armazenamento de senhas de forma segura no banco de dados utilizando `passlib` com o pacote `bcrypt`.
* **Requisições Assíncronas:** Arquitetura assíncrona do FastAPI para lidar com múltiplas requisições de forma eficiente, otimizando a velocidade do sistema .
* **Tipagem de Dados:** Tipagem de dados do Python com FastAPI para tornar o projeto mais robusto, leve e com menos erros de tipo.
* **Documentação Automática:** Documentação interativa gerada automaticamente pelo FastAPI (Swagger UI/Redoc) para testar os endpoints.
* **Variáveis de Ambiente:** Configurações sensíveis do projeto, como chaves secretas, usando variáveis de ambiente com `python-dotenv`.
* **Implantação:** Utilização de `uvicorn` como servidor ASGI.

## Tecnologias Utilizadas

* **Python**
* **FastAPI:** Framework web para construir APIs com Python.
* **Uvicorn:** Servidor ASGI para rodar aplicações FastAPI.
* **SQLAlchemy:** Toolkit SQL e Object-Relational Mapper (ORM) para Python.
* **Passlib[bcrypt]:** Biblioteca para hashing de senhas.
* **python-jose[cryptography]:** Implementação de JWT (JSON Web Tokens).
* **python-dotenv:** Para gerenciar variáveis de ambiente.
* **python-multipart:** Para lidar com requisições multipart (instalado como dependência do `python-jose`, mas explicitamente mencionado no curso).

## Como Rodar o Projeto

### 🔧 Pré-requisitos

- [Docker](https://www.docker.com/) e [Docker Compose](https://docs.docker.com/compose/) instalados.

---
1.  **Clone o Repositório:**
    ```bash
    git clone https://gitlab.com/my-python-studies/pizza-delivery.git
    cd pizza-delivery
    ```

2.  **Construir e Iniciar os Contêineres:**
    ```bash
    docker-compose up -d --build
    ```

3.  **Acesse a API:**
    * **Documentação Interativa (Swagger UI):** `http://127.0.0.1:8000/docs`
    * **Documentação Alternativa (Redoc):** `http://127.0.0.1:8000/redoc`

---

**Link do Curso no YouTube:** [Curso de FastAPI - Rest API com Python (Backend Completo) - Aula 01: Apresentação do Projeto](https://www.youtube.com/watch?v=BtIy2aD8k_w)
**Canal:** [Hashtag Programação](https://www.youtube.com/channel/UCF6sI3k_MvGvJg8W4l4l4_w)