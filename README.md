# Sabor & Arte

Aplicação web de receitas desenvolvida com Django. O projeto apresenta uma
coleção de receitas brasileiras, permite pesquisar receitas pelo nome e abre
uma página com ingredientes e modo de preparo.

## Funcionalidades

- Lista seis receitas brasileiras na página inicial.
- Pesquisa receitas pelo título sem diferenciar maiúsculas de minúsculas.
- Exibe uma página de resultados vazios quando a pesquisa não encontra receitas.
- Abre os detalhes completos de cada receita por meio do identificador.
- Exibe imagem, descrição, categoria, tempo de preparo, porções, ingredientes
  e etapas de preparo.
- Inclui cabeçalho, campo de pesquisa, conteúdo principal e rodapé em todas as
  páginas.
- Disponibiliza o painel administrativo padrão do Django em `/admin/`.

## Receitas disponíveis

| ID | Receita | Categoria |
|---:|---|---|
| 1 | Feijoada completa | Prato principal |
| 2 | Coxinha de frango | Salgado |
| 3 | Pão de queijo mineiro | Lanche |
| 4 | Brigadeiro | Sobremesa |
| 5 | Moqueca baiana | Prato principal |
| 6 | Churrasco brasileiro | Churrasco |

Os dados das receitas ficam em `utils/recipes/factory.py`. Neste momento, as
receitas não são armazenadas no banco de dados nem gerenciadas por modelos do
Django. O PostgreSQL é usado pelos recursos padrão do Django, como
autenticação e painel administrativo.

## Tecnologias

- Python 3.15
- Django 6.1.3
- PostgreSQL
- HTML, CSS e Django Templates
- Font Awesome 5 e Google Fonts

O ambiente de desenvolvimento já incluído no repositório usa uma virtualenv
na pasta `venv/`. Essa pasta não deve ser usada como a única forma de instalar
o projeto em outro computador.

## Estrutura do projeto

```text
Sabor & Arte/
├── base_static/             # Estilos estáticos compartilhados
├── base_templates/          # Templates base utilizados pelos apps
│   └── global/base.html
├── project/                 # Configuração principal do projeto Django
│   ├── settings.py
│   └── urls.py
├── recipes/                 # Aplicação de receitas
│   ├── static/recipes/      # CSS e imagens locais
│   ├── templates/recipes/   # Páginas e partials
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   └── models.py
├── utils/recipes/
│   └── factory.py           # Dados simulados das receitas
├── requirements.txt         # Dependências Python
├── manage.py
└── README.md
```

## Pré-requisitos

- Windows 10 ou 11
- Python 3.12 ou superior compatível com Django 6.1
- PostgreSQL 14 ou superior
- Git opcional, necessário somente para obter ou atualizar o projeto via Git
- Navegador moderno

O projeto foi validado com Python 3.15.2 e Django 6.1.3.

## Instalação no Windows

Abra o PowerShell ou o Prompt de Comando na pasta do projeto.

### 1. Clonar ou entrar no projeto

```powershell
git clone <URL_DO_REPOSITORIO>
cd "Sabor & Arte"
```

Se o projeto já estiver no computador, apenas acesse a pasta:

```powershell
cd "C:\Users\<usuario>\OneDrive\Desktop\Sabor & Arte"
```

### 2. Criar e ativar um ambiente virtual

PowerShell:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Prompt de Comando:

```bat
py -m venv venv
venv\Scripts\activate.bat
```

Caso o PowerShell bloqueie a ativação, permita scripts apenas para a sessão atual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 4. Configurar a conexão PostgreSQL

Crie um banco chamado `sabor_arte` no PostgreSQL. Você pode usar o pgAdmin ou
o `psql`; por exemplo:

```sql
CREATE DATABASE sabor_arte;
```

Crie o arquivo local `.env` a partir do exemplo:

```powershell
Copy-Item .env.example .env
notepad .env
```

No arquivo `.env`, substitua `replace_with_your_postgres_password` pela senha
do usuário PostgreSQL configurado. O arquivo `.env` é local e ignorado pelo
Git; não o compartilhe nem o adicione ao controle de versão. Variáveis de
ambiente já definidas no sistema têm precedência sobre os valores desse arquivo.

O aplicativo usa `sabor_arte` como banco, `postgres` como usuário,
`localhost` como host e `5432` como porta, a menos que esses valores sejam
substituídos no `.env` ou no ambiente. Em produção, configure os valores na
plataforma de hospedagem, sem armazenar senhas no código ou no repositório.

### 5. Aplicar as migrações

```powershell
python manage.py migrate
```

As migrações criam as tabelas padrão do Django no PostgreSQL. O banco SQLite
antigo, se existir, não é migrado automaticamente. Como as receitas são dados
definidos em Python e não persistidos no banco, elas continuam disponíveis sem
importação de dados.

## Executar o aplicativo

Com o ambiente virtual ativo:

```powershell
python manage.py runserver
```

Acesse:

- Página inicial: http://127.0.0.1:8000/
- Detalhes da primeira receita: http://127.0.0.1:8000/recipes/1/
- Painel administrativo: http://127.0.0.1:8000/admin/

Para parar o servidor, pressione `Ctrl+C`.

## Como usar

### Pesquisar uma receita

1. Abra a página inicial.
2. Digite parte ou todo o título da receita no campo de pesquisa.
3. Pressione Enter ou clique no botão de lupa.
4. O resultado será filtrado por correspondência no título.

A pesquisa ignora maiúsculas e minúsculas. Por exemplo, `MOQUECA` encontra
`Moqueca baiana`.

### Abrir os detalhes

Na página inicial, clique em `ver mais...` no cartão desejado. O endereço
segue o padrão:

```text
/recipes/<id>/
```

Exemplos válidos:

- `/recipes/1/`
- `/recipes/2/`
- `/recipes/6/`

IDs inexistentes retornam a página de erro 404 com a mensagem
`Receita não encontrada`.

### Usar o painel administrativo

Antes de acessar o painel pela primeira vez, crie um superusuário:

```powershell
python manage.py createsuperuser
```

Informe nome de usuário, email e senha quando solicitado. Depois, acesse
`/admin/` e use as credenciais criadas.

## Rotas

| Método | Rota | Finalidade |
|---|---|---|
| `GET` | `/` | Lista todas as receitas ou filtra pelo parâmetro `search` |
| `GET` | `/recipes/<id>/` | Exibe os detalhes de uma receita |
| `GET` | `/admin/` | Abre o painel administrativo do Django |

Exemplo de pesquisa pela URL:

```text
http://127.0.0.1:8000/?search=brigadeiro
```

## Desenvolvimento

### Executar o sistema de verificação

```powershell
python manage.py check
```

### Executar os testes

```powershell
python manage.py test
```

Os testes cobrem:

- Nome profissional exibido no site.
- Uso de imagens locais.
- Quantidade de receitas e cartões na página inicial.
- Pesquisa por nome, com correspondência sem diferenciação de maiúsculas.
- Mensagem de nenhum resultado.
- Ingredientes e etapas de preparo nas páginas de detalhes.

### Criar migrações

Caso modelos do projeto sejam adicionados ou alterados:

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Coletar arquivos estáticos

Em um ambiente preparado para produção:

```powershell
python manage.py collectstatic
```

O diretório configurado como destino é `staticfiles/`.

## Arquivos estáticos e imagens

Os estilos da aplicação estão em:

- `base_static/global/css/global-styles.css`
- `recipes/static/recipes/css/styles.css`

As imagens das seis receitas estão em
`recipes/static/recipes/images/`.

O arquivo `recipes/static/recipes/images/image-sources.txt` registra as fontes
e licenças das imagens locais.

## Configurações locais

As principais configurações estão em `project/settings.py`:

- Banco de dados: PostgreSQL, configurado pelas variáveis `POSTGRES_DB`,
  `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT` e
  `POSTGRES_SSLMODE`.
- Segredo Django: `DJANGO_SECRET_KEY`; em desenvolvimento local, o projeto
  usa um valor inseguro de desenvolvimento se a variável não estiver definida.
- Depuração: `DJANGO_DEBUG`, habilitada por padrão apenas para desenvolvimento.
- Hosts permitidos: `DJANGO_ALLOWED_HOSTS`, separados por vírgula.
- Origens confiáveis para CSRF: `DJANGO_CSRF_TRUSTED_ORIGINS`, separadas por vírgula.
- Idioma padrão: `en-us`.
- Fuso horário: `UTC`.
- Template base global: `base_templates/`.
- Diretório estático compartilhado: `base_static/`.
- Aplicativo Django instalado: `recipes`.

### Preparar a configuração de produção

Na plataforma de hospedagem, configure estas variáveis sem armazená-las no
repositório:

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY` com uma chave aleatória exclusiva para produção. Gere
  uma com `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`.
- `DJANGO_ALLOWED_HOSTS` com o domínio do site, sem `https://`.
- `DJANGO_CSRF_TRUSTED_ORIGINS` com as origens completas, incluindo protocolo,
  por exemplo `https://seu-dominio.com`.
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` e
  `POSTGRES_PORT` com os dados do PostgreSQL hospedado. Configure
  `POSTGRES_SSLMODE` conforme o provedor (geralmente `require` em produção).

Com `DJANGO_DEBUG=False`, o Django exige uma `DJANGO_SECRET_KEY` e ativa
cookies seguros e redirecionamento HTTPS. O proxy da hospedagem deve enviar
`X-Forwarded-Proto` corretamente.

### PostgreSQL hospedado no Supabase

1. No [painel do Supabase](https://supabase.com/dashboard), crie um projeto e
   escolha uma região próxima da futura hospedagem do app. Defina uma senha
   forte e exclusiva para o banco; não reutilize a senha de desenvolvimento.
2. No projeto, abra **Connect** e escolha **Session pooler** para a conexão
   Django quando a hospedagem do app usar rede IPv4. A conexão direta só é
   adequada se a rede do app tiver suporte IPv6 ou IPv4 habilitado no projeto.
3. Use a string apresentada pelo Supabase para preencher as variáveis de
   ambiente da hospedagem. O usuário do pooler de sessão contém o identificador
   do projeto (por exemplo, `postgres.<project-ref>`); copie host, porta,
   usuário e banco exatamente da string, sem incluir a senha no repositório.
4. Configure `POSTGRES_SSLMODE=require`. Configure também
   `DJANGO_DEBUG=False`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` e
   `DJANGO_CSRF_TRUSTED_ORIGINS` no painel da hospedagem.
5. Depois de salvar as variáveis, execute `python manage.py migrate` no
   ambiente de produção para criar as tabelas Django.

Não publique nem envie a senha do banco ou a `DJANGO_SECRET_KEY` em mensagens,
arquivos versionados ou logs. A documentação do Supabase explica os modos de
conexão e onde copiar os dados em
[Connect to your database](https://supabase.com/docs/guides/database/connecting-to-postgres).

### Publicar no Render

O arquivo `render.yaml` prepara um serviço web no Render usando Gunicorn,
WhiteNoise e o PostgreSQL do Supabase. Para publicar:

1. Envie o repositório ao GitHub e, no Render, crie um **Blueprint** conectado
   a esse repositório.
2. Revise e aplique a configuração. O arquivo `.env` local não é enviado ao
   Render. Depois de criar o serviço, abra **Environment** e adicione
   `POSTGRES_PASSWORD` com a senha do banco Supabase.
3. Salve a variável e inicie um novo deploy. Como o Blueprint marca essa
   variável como `sync: false`, o valor é configurado apenas no painel do
   Render, nunca no `render.yaml` ou no Git.
4. O build instala as dependências, coleta os arquivos estáticos e aplica as
   migrações. O Render gera `DJANGO_SECRET_KEY` e fornece o host e a URL
   `onrender.com` para as configurações de host e CSRF.
5. Quando o deploy terminar, abra a URL `.onrender.com` exibida no painel.

O blueprint usa o plano gratuito, que pode suspender o serviço quando estiver
inativo. Para usar domínio próprio, adicione o domínio ao serviço e configure
`DJANGO_ALLOWED_HOSTS` e `DJANGO_CSRF_TRUSTED_ORIGINS` no painel do Render.

## Limitações atuais

- As receitas são dados simulados em Python, não registros de banco.
- Não existe criação, edição ou exclusão de receitas pela interface.
- Não existe sistema de categorias, usuários ou favoritos.
- Não existe API REST.
- A categoria exibida nos cartões é apenas informação do objeto da receita.
- Os dados não são alterados por migrações.

## Solução de problemas

### `python` não é reconhecido

Teste uma das opções:

```powershell
py --version
py manage.py runserver
```

Se o Python não estiver instalado, instale-o pelo instalador oficial e marque
a opção que adiciona Python ao `PATH`.

### O ambiente virtual não ativa no PowerShell

Execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### `No module named django`

Confirme que o ambiente virtual está ativo e reinstale o Django:

```powershell
python -m pip install -r requirements.txt
```

### Não foi possível conectar ao PostgreSQL

Se aparecer `fe_sendauth: no password supplied`, confira se substituiu o
valor de exemplo em `.env` pela senha correta do usuário PostgreSQL. Também
confirme que o serviço está em execução, que o banco existe e que os demais
valores de conexão no `.env` correspondem ao servidor.

Se aparecer `password authentication failed`, a senha em `.env` não coincide
com a senha atual do usuário no PostgreSQL. Altere a senha desse usuário pela
ferramenta administrativa do PostgreSQL para que coincida com a configuração
local; não inclua a senha real neste README.

### Porta 8000 já está em uso

Inicie o servidor em outra porta:

```powershell
python manage.py runserver 8080
```

### Receita não encontrada

Os detalhes válidos vão de `1` a `6`, conforme os dados em
`utils/recipes/factory.py`. IDs fora desse intervalo retornam 404.

## Licenças das imagens

As imagens locais são cópias de fotos da Wikimedia Commons e possuem
atribuições registradas em
`recipes/static/recipes/images/image-sources.txt`. Consulte os arquivos
originalmente citados antes de redistribuir ou reutilizar as imagens.

