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
