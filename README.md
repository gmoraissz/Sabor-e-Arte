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
Django. O projeto usa SQLite apenas para os recursos padrão do Django, como
autenticação e painel administrativo.

## Tecnologias

- Python 3.15
- Django 6.1.3
- SQLite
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
├── db.sqlite3               # Banco SQLite local
├── manage.py
└── README.md
```

## Pré-requisitos

- Windows 10 ou 11
- Python 3.12 ou superior compatível com Django 6.1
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

### 3. Instalar o Django

```powershell
python -m pip install --upgrade pip
python -m pip install Django==6.1.3
```

### 4. Aplicar as migrações

```powershell
python manage.py migrate
```

O banco `db.sqlite3` já pode existir no repositório. As migrações não alteram
os dados das receitas, que são carregados pela fábrica definida no projeto.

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

O diretório configurado como destino é `static/`.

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

- Banco de dados: SQLite, em `db.sqlite3`.
- Idioma padrão: `en-us`.
- Fuso horário: `UTC`.
- Modo de depuração: `DEBUG = True`.
- Hosts permitidos: vazio, adequado para desenvolvimento local.
- Template base global: `base_templates/`.
- Diretório estático compartilhado: `base_static/`.
- Aplicativo Django instalado: `recipes`.

Antes de publicar em produção, o projeto deve ter uma configuração separada
para ambiente real, com pelo menos:

- `SECRET_KEY` obtida de uma variável de ambiente ou serviço de configuração.
- `DEBUG = False`.
- `ALLOWED_HOSTS` contendo os nomes de domínio autorizados.
- Arquivos estáticos servidos por servidor web ou serviço de CDN.
- Proteção HTTPS e configurações de segurança adequadas.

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
python -m pip install Django==6.1.3
```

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

