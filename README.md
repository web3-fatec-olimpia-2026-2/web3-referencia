# Aula 02

Repositório de referência de **Desenvolvimento Web III** (ISW-030) — FATEC Olímpia, 2026/2.
Esta branch, `aula02`, continua o Hello World da `aula-01` e acrescenta a **persistência de dados**: o primeiro `model` do Django.

---

## O que esta aula fez

Na `aula-01`, o projeto respondia a uma requisição com uma página (o Hello World, na app `saudacao`). Mas nada ficava guardado — desligou o servidor, perdeu tudo.

A `aula02` resolve isso. Foi criada uma aplicação nova, `reservas`, com um **model** — a estrutura que vira uma tabela no banco de dados — e o model foi registrado no **Django Admin**, uma tela pronta para cadastrar e ver os dados.

**Conceitos da aula:**

- **Model é uma classe.** Uma classe Python que herda de `models.Model`. É a ponte com Orientação a Objetos: a classe é a "ficha de cadastro" em branco; cada objeto é uma ficha preenchida.
- **Campo é atributo é coluna.** Cada atributo da classe (`nome`, `documento`, `data_checkin`) vira uma coluna da tabela. O tipo do campo (`CharField`, `DateField`) diz ao banco o que pode ser guardado ali.
- **Migrations** são a ponte da classe até o banco:
  - `makemigrations` lê a classe e escreve a *receita* da tabela (a planta da obra);
  - `migrate` executa a receita e cria a tabela de verdade (levanta a parede).
- **Migração = controle de versão do banco.** É o mesmo princípio do Git, mas para a estrutura dos dados. Por isso versionamos a migração, não o arquivo do banco.
- **Django Admin.** Registrando o model em `admin.py`, o Django gera automaticamente uma tela de administração para cadastrar, ver, editar e apagar registros. A tela nasce da classe: os campos do formulário são os atributos do model.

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
| `reservas/admin.py` | Model `Hospede` registrado no Django Admin |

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

**6. Criar um usuário administrador** (para entrar no Admin):
```bash
python3 manage.py createsuperuser
```
*A senha não aparece enquanto você digita — é normal.*

**7. Rodar o servidor:**
```bash
python3 manage.py runserver
```
Abra no navegador:
- Hello World (aula-01): `http://127.0.0.1:8000`
- **Admin — cadastrar hóspedes:** `http://127.0.0.1:8000/admin`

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
    ├── admin.py          ← registra o model no Django Admin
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