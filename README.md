# Aula 01 — Hello World Django
### 03/08/2026 · Unidade 1 · ISW-030

Resultado do Kata executado em sala: do ambiente zerado à primeira página no ar.

## O que tem aqui

| Arquivo | No resort | O que faz |
|---|---|---|
| `manage.py` | A chave da administração | Executa os comandos do projeto |
| `portal/settings.py` | O regimento interno | Configuração do complexo |
| `portal/urls.py` | O painel de ramais | Decide qual view atende cada URL |
| `saudacao/views.py` | O recepcionista | Atende `/ola/` e devolve a resposta |

## Como rodar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install django
python3 manage.py runserver
```

Abra **http://127.0.0.1:8000/ola/**

## 🏆 Seu desafio

Troque o texto em `saudacao/views.py` pelo **seu nome**, salve e recarregue.

## Deu erro?

Consulte o quadro de erros do **Cartão de Bordo do Terminal**.
Lembre: leia sempre a **última linha** da mensagem em vermelho.

# Aula 02 - Migrations e Banco

Repositório de referência de **Desenvolvimento Web III** (ISW-030) — FATEC Olímpia, 2026/2.
Esta branch, `aula02`, continua o Hello World da `aula-01` e acrescenta a **persistência de dados**: o primeiro `model` do Django.

---

## O que esta aula fez

Na `aula-01`, o projeto respondia a uma requisição com uma página (o Hello World, na app `saudacao`). Mas nada ficava guardado — desligou o servidor, perdeu tudo.

A `aula-02` resolve isso. Foi criada uma aplicação nova, `reservas`, com um **model** — a estrutura que vira uma tabela no banco de dados.

**Conceitos da aula:**

- **Model é uma classe.** Uma classe Python que herda de `models.Model`. É a ponte com Orientação a Objetos: a classe é a "ficha de cadastro" em branco; cada objeto é uma ficha preenchida.
- **Campo é atributo é coluna.** Cada atributo da classe (`nome`, `documento`, `data_checkin`) vira uma coluna da tabela. O tipo do campo (`CharField`, `DateField`) diz ao banco o que pode ser guardado ali.
- **Migrations** são a ponte da classe até o banco:
  - `makemigrations` lê a classe e escreve a *receita* da tabela (a planta da obra);
  - `migrate` executa a receita e cria a tabela de verdade (levanta a parede).
- **Migração = controle de versão do banco.** É o mesmo princípio do Git, mas para a estrutura dos dados. Por isso versionamos a migração, não o arquivo do banco.

**O model criado** (`reservas/models.py`):

```python
class Hospede(models.Model):
    nome = models.CharField(max_length=100)
    documento = models.CharField(max_length=20)
    data_checkin = models.DateField()
```

---

## O que mudou em relação à aula-01

| Arquivo | Mudança |
|---|---|
| `reservas/` | **Aplicação nova** (criada com `startapp`) |
| `reservas/models.py` | Model `Hospede` |
| `reservas/migrations/0001_initial.py` | Migração que cria a tabela |
| `portal/settings.py` | App `reservas` registrada em `INSTALLED_APPS` |

> No GitHub, dá para ver a diferença exata comparando as branches:
> `aula-01...aula02`

---

## Como rodar este projeto

Pré-requisito: WSL com Ubuntu, Python 3 e Git instalados (ver material da Aula 01 / ER01).

**1. Clonar o repositório e entrar na pasta:**
```bash
git clone https://github.com/web3-fatec-olimpia-2026-2/web3-referencia.git
cd web3-referencia
```

**2. Ir para a branch da aula:**
```bash
git checkout aula02
```

**3. Criar e ativar o ambiente virtual:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```
*Confirme:* o começo da linha passa a mostrar `(.venv)`.

**4. Instalar o Django:**
```bash
pip install django
```

**5. Criar o banco a partir das migrações:**
```bash
python3 manage.py migrate
```
*O arquivo do banco (`db.sqlite3`) não vem no repositório — ele é recriado aqui, a partir das migrações. É para isso que elas existem.*

**6. Rodar o servidor:**
```bash
python3 manage.py runserver
```
Abra no navegador: `http://127.0.0.1:8000`

---

## Estrutura do projeto

```
web3-referencia/
├── manage.py
├── portal/               ← o projeto (configuração geral)
│   ├── settings.py       ← INSTALLED_APPS registra as apps
│   └── urls.py           ← roteamento
├── saudacao/             ← app da aula-01 (Hello World)
└── reservas/             ← app da aula02 (dados)
    ├── models.py         ← o model Hospede
    └── migrations/       ← as receitas das tabelas
```

---

## Erros comuns ao rodar

| Erro | Causa | Correção |
|---|---|---|
| `(.venv)` não aparece | Ambiente desligado | `source .venv/bin/activate` |
| `No changes detected` | App não registrada ou arquivo não salvo | Conferir `'reservas',` no `settings.py` |
| `ModuleNotFoundError: reservas` | App não registrada | Adicionar `'reservas',` em `INSTALLED_APPS` |
| `Exec format error` no `code .` | Interop do WSL travado | Reabrir o terminal; se persistir, `wsl --shutdown` no PowerShell |

Dúvidas: canal **Dúvidas** no Teams da disciplina.

---

*ISW-030 Desenvolvimento Web III · FATEC Olímpia · Centro Paula Souza · 2026/2*