# Sistema de Gerenciamento de Clínica de Saúde Mental

## Visão Geral

Sistema web completo para gerenciamento de clínica de saúde mental, desenvolvido com Flask e MySQL. O sistema permite o gerenciamento de pacientes, profissionais, consultas, agendamentos e controle de acessos.

## Tecnologias Utilizadas

| Tecnologia | Versão | Descrição |
|-----------|--------|-----------|
| **Python** | 3.7+ | Linguagem de programação |
| **Flask** | 3.1.3 | Framework web |
| **SQLAlchemy** | 2.0.48 | ORM para banco de dados |
| **MySQL** | 8.0+ | Banco de dados relacional |
| **PyMySQL** | 1.1.2 | Driver MySQL para Python |
| **Gunicorn** | 21.2.0 | Servidor WSGI para produção |

## Estrutura do Projeto

```
clinica-responsivo/
├── app/
│   ├── __init__.py           # Inicialização da aplicação
│   ├── models.py             # Modelos de dados (SQLAlchemy)
│   ├── routes.py             # Rotas e controladores
│   ├── templates/            # Templates HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── pacientes/
│   │   ├── profissionais/
│   │   ├── consultas/
│   │   ├── agendamentos/
│   │   └── acessos/
│   └── static/               # Arquivos estáticos
│       ├── img/
│       └── js/
├── config.py                 # Configurações da aplicação
├── wsgi.py                   # Ponto de entrada para Gunicorn
├── run.py                    # Executar em desenvolvimento
├── requirements.txt          # Dependências Python
├── Procfile                  # Configuração para Render
├── render.yaml               # Configuração detalhada do Render
├── .env.example              # Exemplo de variáveis de ambiente
├── .env                      # Variáveis de ambiente (não commitar)
└── .gitignore                # Arquivos ignorados pelo Git
```

## Instalação Local

### Pré-requisitos

- Python 3.7 ou superior
- MySQL Server 8.0 ou superior (para desenvolvimento local sem Railway)
- Git

### Passos de Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/clinica-saude-mental.git
   cd clinica-responsivo
   ```

2. **Crie um ambiente virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o banco de dados (opção 1: Railway):**
   - Crie um serviço MySQL no Railway. Ele fornecerá uma `DATABASE_URL`.
   - Crie um arquivo `.env` na raiz do projeto com:
     ```
     DATABASE_URL="sua_database_url_do_railway"
     ```
   - **Importante**: O Railway cria o banco de dados e o esquema automaticamente. Não é necessário executar comandos `mysql` localmente se estiver usando o Railway.

5. **Configure o banco de dados (opção 2: Local MySQL):**
   - Se não estiver usando Railway, configure um MySQL localmente:
     ```bash
     # Crie o banco de dados
     mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS clinica_db;"
     
     # Configure o usuário
     mysql -u root -p -e "CREATE USER IF NOT EXISTS 'root'@'localhost' IDENTIFIED BY 'password';"
     mysql -u root -p -e "GRANT ALL PRIVILEGES ON clinica_db.* TO 'root'@'localhost';"
     mysql -u root -p -e "FLUSH PRIVILEGES;"
     ```
   - Crie um arquivo `.env` na raiz do projeto com:
     ```
     MYSQL_HOST=localhost
     MYSQL_USER=root
     MYSQL_PASSWORD=password
     MYSQL_DB=clinica_db
     MYSQL_PORT=3306
     ```

6. **Execute a aplicação:**
   ```bash
   python run.py
   ```

7. **Acesse a aplicação:**
   Abra seu navegador e acesse `http://localhost:8080`

## Deploy no Render

### Pré-requisitos

- Conta no [Render](https://render.com)
- Repositório no GitHub
- Banco de dados MySQL hospedado no [Railway](https://railway.app) (recomendado) ou outro provedor.

### Passos para Deploy

1. **Prepare o repositório:**
   ```bash
   git add .
   git commit -m "Preparar para deploy no Render com Railway MySQL"
   git push origin main
   ```

2. **Crie um novo serviço no Render:**
   - Acesse [https://dashboard.render.com](https://dashboard.render.com)
   - Clique em "New +" e selecione "Web Service"
   - Conecte seu repositório do GitHub
   - Selecione o repositório `clinica-saude-mental`

3. **Configure o serviço:**
   - **Name:** clinica-saude-mental
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn wsgi:app`
   - **Plan:** Free (ou superior conforme necessário)

4. **Configure as variáveis de ambiente:**
   - Clique em "Environment"
   - Adicione as seguintes variáveis:
     - `FLASK_ENV`: `production`
     - `SECRET_KEY`: (gere uma chave secreta forte)
     - `DATABASE_URL`: (A URL de conexão do seu banco de dados MySQL no Railway)

5. **Deploy:**
   - Clique em "Create Web Service"
   - Aguarde o build e deploy serem concluídos
   - Acesse a URL fornecida pelo Render

## Configuração do Banco de Dados

### Criar o Banco de Dados (Railway)

Ao criar um serviço MySQL no Railway, ele automaticamente provisiona o banco de dados e fornece a `DATABASE_URL`. O esquema das tabelas será criado automaticamente pelo SQLAlchemy na primeira inicialização da aplicação.

### Criar o Banco de Dados (Local)

```sql
CREATE DATABASE IF NOT EXISTS clinica_db;
CREATE USER IF NOT EXISTS 'root'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON clinica_db.* TO 'root'@'localhost';
FLUSH PRIVILEGES;
```

### Aplicar o Esquema

O esquema será criado automaticamente quando a aplicação for iniciada pela primeira vez. Se precisar criar manualmente (apenas para MySQL local):

```bash
mysql -u root -p clinica_db < ../mysql_schema.sql
```

## Funcionalidades

### Módulo de Pacientes
- Cadastro e gerenciamento de pacientes
- Histórico médico
- Contato de emergência
- Visualização de consultas e agendamentos

### Módulo de Profissionais
- Cadastro de profissionais de saúde
- Especialidades
- Número de registro profissional
- Associação com usuários do sistema

### Módulo de Consultas
- Registro de consultas realizadas
- Diagnóstico e prescrição
- Observações e anotações
- Histórico completo

### Módulo de Agendamentos
- Agendamento de consultas
- Gerenciamento de horários
- Status de agendamento
- Notificações

### Módulo de Acessos
- Controle de usuários
- Autenticação segura
- Alteração de senha
- Permissões de acesso

## Variáveis de Ambiente

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `FLASK_ENV` | Ambiente de execução | development |
| `SECRET_KEY` | Chave secreta da aplicação | clinica-secreta-dev |
| `DATABASE_URL` | URL de conexão completa do banco de dados (Railway) | N/A |
| `MYSQL_HOST` | Host do banco de dados (fallback para local) | localhost |
| `MYSQL_USER` | Usuário do banco (fallback para local) | root |
| `MYSQL_PASSWORD` | Senha do banco (fallback para local) | password |
| `MYSQL_DB` | Nome do banco (fallback para local) | clinica_db |
| `MYSQL_PORT` | Porta do MySQL (fallback para local) | 3306 |
| `PORT` | Porta da aplicação | 8080 |

## Segurança

### Recomendações para Produção

1. **Altere a chave secreta:**
   ```python
   SECRET_KEY = 'gere-uma-chave-aleatoria-forte-aqui'
   ```

2. **Use HTTPS:**
   - O Render fornece SSL/TLS automaticamente
   - Configure `SESSION_COOKIE_SECURE = True` em produção

3. **Proteja o banco de dados:**
   - Use senhas fortes
   - Restrinja o acesso ao banco
   - Faça backups regulares

4. **Atualizações de segurança:**
   - Mantenha as dependências atualizadas
   - Execute `pip install --upgrade -r requirements.txt`

## Troubleshooting

### Erro: "Can't connect to MySQL server"
- Verifique se o MySQL está rodando (local)
- Confirme as credenciais em `.env` ou `DATABASE_URL`
- Teste a conexão: `mysql -u root -p -h localhost` (local)

### Erro: "Access denied for user"
- Verifique a senha do MySQL
- Confirme que o usuário foi criado corretamente
- Execute: `mysql -u root -p -e "SELECT USER();"`

### Erro: "No module named 'app'"
- Verifique se está no diretório correto
- Confirme que o ambiente virtual está ativado
- Reinstale as dependências: `pip install -r requirements.txt`

## Suporte e Documentação

- [Documentação Flask](https://flask.palletsprojects.com/)
- [Documentação SQLAlchemy](https://docs.sqlalchemy.org/)
- [Documentação MySQL](https://dev.mysql.com/doc/)
- [Documentação Render](https://render.com/docs)
- [Documentação Railway](https://docs.railway.app/)

## Licença

Este projeto está licenciado sob a MIT License.

## Autor

Desenvolvido pela **Manus AI** com suporte profissional.
