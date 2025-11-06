# 🔐 Sistema de Login Seguro (Angular + Flask)

Este repositório contém dois projetos separados que formam um sistema de login completo e seguro: um frontend em Angular e um backend em Flask com autenticação via `bcrypt` e persistência de dados em SQLite.

**⚠ Ponto Crucial:** A comunicação entre o Angular (porta 4200) e o Flask (porta 5000) foi configurada via `flask-cors`. **O servidor Flask deve ser sempre iniciado primeiro!**

---

## 📂 Visão Geral e Arquivos

| Projeto | Tecnologia | Função | Pasta | Arquivo Principal | Porta Padrão |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Backend** | Python/Flask/SQLite | Autenticação, hash de senha (`bcrypt`) e API REST. | `login-app-sqlite` | `login_system_secure.py` | `5000` |
| **Frontend** | Angular | Interface de login e comunicação HTTP. | `ANGULAR-LOGIN-APP` | `app.ts` / `login.ts` | `4200` |

---

## ⚙️ 1. Configuração e Dependências

### A. Backend (Pasta: `login-app-sqlite`)

1.  **Navegue** até a pasta do seu backend no terminal:
    ```bash
    cd [Caminho para sua pasta]\login-app-sqlite
    ```

2.  **Instale as dependências Python** necessárias para segurança e CORS:
    ```bash
    pip install Flask flask-cors bcrypt
    ```

### B. Frontend (Pasta: `ANGULAR-LOGIN-APP`)

1.  **Navegue** até a pasta do seu frontend no terminal:
    ```bash
    cd [Caminho para sua pasta]\ANGULAR-LOGIN-APP
    ```

2.  **Instale as dependências** do Node.js:
    ```bash
    npm install
    ```

---

## 🚀 2. Instruções de Execução (Ordem Correta)

Para que o login funcione, o backend (Flask) deve estar ativo para que o frontend (Angular) possa enviar a requisição de login. Use **dois terminais separados**.

### Passo 1: Iniciar o Servidor Flask (Backend)

Este passo é o mais importante, pois garante que o código **corrigido** de CORS (`login_system_secure.py`) esteja em execução.

1.  Abra o **Terminal A**.
2.  Navegue até a pasta `login-app-sqlite`.
3.  **Execute o arquivo corrigido:**

    ```bash
    python login_system_secure.py
    ```

4.  **Confirmação:** O terminal deve mostrar `* Running on http://127.0.0.1:5000`.

    > **✅ Teste Rápido de Rota (Crucial):**
    >
    > Para garantir que as correções de CORS estão ativas, acesse **`http://localhost:5000/test`** no seu navegador. Se o código correto estiver rodando, você verá a mensagem: `Servidor Flask Rodando e Carregando Novo Código!`.

### Passo 2: Iniciar o Servidor Angular (Frontend)

1.  Abra o **Terminal B**.
2.  Navegue até a pasta `ANGULAR-LOGIN-APP`.
3.  Execute o servidor Angular:

    ```bash
    ng serve --open
    ```

4.  **Confirmação:** O navegador abrirá `http://localhost:4200` exibindo a tela de login.

---

## 🔑 3. Credenciais de Teste

O script Python registra automaticamente estes usuários para teste na inicialização.

| Usuário | Senha |
| :--- | :--- |
| **secure\_user** | `mysecretpassword123` |
| **admin** | `superadminpass` |

### Fluxo de Teste

1.  Insira as credenciais de sucesso (`secure_user`/`mysecretpassword123`).
2.  Clique em **Entrar**.
3.  **No terminal Flask**, você verá o log de `Requisição POST recebida na rota /login.`.
4.  **No navegador**, a mensagem de erro CORS estará resolvida, e o login será bem-sucedido.