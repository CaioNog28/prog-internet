# GameShelf — API de catálogo de jogos

Projeto individual da disciplina **Programação para Internet**. O sistema permite cadastrar e organizar jogos, consultar os registros por uma API JSON e consumir essa API em uma página web com JavaScript (`fetch`).

## Tecnologias

- Python 3.12 ou superior
- Django 6.1.3
- SQLite
- HTML, CSS e JavaScript (Fetch API)

## Como instalar e executar (Windows)

1. Clone ou baixe este repositório.
2. Abra oterminal na pasta do projeto.
3. Crie o ambiente virtual:

   ```bash
   python -m venv vent
   ```

4. Ative o ambiente virtual:

   ```bash
   vent\Scripts\activate
   ```

5. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

6. Crie as tabelas do banco:

   ```bash
   python manage.py migrate
   ```

7. Carregue os tês jogos e o usuario de demonstração do arquivo de dados:


   ```bash
   python manage.py loaddata dados.json
   ```

8. Inicie o servidor:

   ```bash
   python manage.py runserver
   ```

9. Acesse a página em <http://127.0.0.1:8000/> e o painel administrativo em <http://127.0.0.1:8000/admin/>.

### Linux ou macOS

No passo 4, use:

```bash
source venv/bin/activate
```

Os demais comandos são iguais.

## Acesso de teste ao admin

- **Usurário:** `admin`
- **Senha:** `AdminJogos2026!`

Essas credenciais são exclusivamente para avaliação acadêmica. O projeto está em um repositório público; não reutilize essa senha em outros serviços.

## Dados de demonstração

O repositório inclui `catalogo/fixtures/dados.json`, no formato de fixture JSON do Django (compatível com `dumpdata`), com tês jogos de exemplo e a conta de administrador para avaliação. Depois de executar `migrate`, use `loaddata dados.json` para carregar os registros. O banco SQLite local (`db.sqlite3`) não é versionado; ele é criado no primeiro uso.

## Model

O model `Jogo` possui cinco campos, usando três tipos de dados:

| Campo | Tipo | Descrição |
|---|---|---|
| `titulo` | `CharField` | Nome do jogo |
| `plataforma` | `CharField` | Plataforma em que o jogo pode ser executado |
| `genero` | `CharField` | Gênero do jogo |
| `ano_lancamento` | `PositiveSmallIntegerField` | Ano de lançamento |
| `concluido` | `BooleanField` | Indica se o jogo foi concluído |

O projeto está registrado no Django Admin e permite pesquisa, filtros e ordenação.

## Rotas da API

Todas as respostas da API são JSON, exceto a exclusão bem-sucedida, que retorna HTTP 204 sem conteúdo.

| Método | URL | Descrição | Respostas |
|---|---|---|---|
| GET | `/api/jogos/` | Lista todos os jogos | 200 |
| POST | `/api/jogos/` | Cadastra um jogo | 201, 400 |
| GET | `/api/jogos/<id>/` | Busca um jogo pelo ID | 200, 404 |
| PUT | `/api/jogos/<id>/` | Altera os dados de um jogo | 200, 400, 404 |
| DELETE | `/api/jogos/<id>/` | Exclui um jogo | 204, 404 |

### Campos obrigatórios no POST

`titulo`, `plataforma`, `genero` e `ano_lancamento`. O campo `concluido` é opcional e, quando omitido, começa como `false`. Dados incompletos ou inválidos geram status 400 e uma mensagem no formato JSON.

O método PUT aceita atualização parcial. Um ID inexistente gera status 404 com mensagem JSON.

## Página que consome a API

A rota  `/` exhibe o catálogo e usa  `fetch` para:

- listar todos os jogos;
- cadastrar um jogo sem recarregar a página;
- alterar o título ou marcar/reabrir um jogo como concluído;
- excluir um jogo;
- exibir na página mensagens de sucesso e erros enviados pela API.

## Testes automatizados

Com o ambiente virtual ativo e as dependências instaladas, execute:

```bash
python manage.py test
```

Os testes cobrem listagem, cadastro, validação de campos, busca de ID inexistente, atualização e exclusão.

## Observações

- O diretório `venv/` não deve ser enviado ao GitHub; ele está listado no `.gitignore`.
- O arquivo `requirements.txt` registra as dependências do projeto.
- O `dados.json` é a opção usada para disponibilizar os registros de teste ao professor, conforme o enunciado.
- `@csrf_exempt` foi usado nas views de API para simplificar o consumo por `fetch` neste exercício didático. Em aplicações reais, a API deve implementar autenticação e proteção apropriadas.
