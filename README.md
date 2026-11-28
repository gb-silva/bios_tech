# BIOS-TECH

**Site institucional de uma assistência técnica especializada em computadores.**

O BIOS-TECH é um projeto desenvolvido com o intuito de ajudar a divulgar meus serviços de informática

## Funcionalidades (em progresso)

- **Contato:** formulário para envio de solicitações de atendimento.
- **Anexos:** possibilidade de enviar imagens junto à solicitação, permitindo uma melhor identificação do problema.
- **Envio de e-mail:** encaminhamento automático das solicitações para o e-mail da empresa.
- **Honeypot:** mecanismo de proteção contra envios automatizados de formulários.
- **Página de erro 404:** tratamento de páginas não encontradas.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| HTML5 | Estruturação das páginas |
| CSS3 | Estilização e layout |
| Python | Desenvolvimento da aplicação |
| Flask | Framework para gerenciamento das rotas e requisições |
| Jinja2 | Renderização dinâmica dos templates |
| SMTP | Envio de mensagens por e-mail |

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
```

### 2. Entre na pasta do projeto

```bash
cd SEU-REPOSITORIO
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux:**
```bash
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install flask python-dotenv
```

### 5. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
PERSONAL_EMAIL=seu_email@gmail.com
PERSONAL_PASSWORD_APP=sua_senha_de_aplicativo
```

As credenciais devem permanecer privadas e não devem ser enviadas ao GitHub.

### 6. Execute a aplicação

```bash
python app.py
```

Após iniciar o servidor, acesse:

```text
http://127.0.0.1:5000
```

## Segurança

O projeto adota algumas medidas para proteger o formulário de contato e o envio de arquivos:

- Utilização de variáveis de ambiente para armazenar credenciais.
- Autenticação SMTP e conexão protegida por TLS.
- Campo Honeypot para identificação de envios automatizados.
- Verificação do tipo MIME dos arquivos anexados.

**Desenvolvido por:** Gabriel Almeida da Silva
