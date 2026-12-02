<div align="center">

# Agenda de Contatos

**Agenda desktop em Python com Tkinter e SQLite.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

</div>

## Sobre

Agenda de contatos pessoais com interface desktop em **Tkinter** e persistência local em **SQLite**. Permite adicionar, listar, editar, excluir e buscar contatos, com banco criado automaticamente na primeira execução.

## Funcionalidades

- Adicionar contatos com nome, telefone, e-mail e endereço.
- Listar contatos em tabela.
- Editar contato selecionado.
- Excluir contato com confirmação.
- Buscar por nome.
- Limpar campos do formulário.
- Banco SQLite criado automaticamente (`banco.db`).

## Stack

| Tecnologia | Uso |
|---|---|
| Python 3 | Linguagem |
| Tkinter | Interface gráfica |
| SQLite | Banco local |

## Estrutura

```text
.
├── projeto.py     # aplicação completa
├── banco.db       # criado automaticamente (não versionar)
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.10+
- Tkinter (incluído no instalador do Windows; no Linux pode exigir `python3-tk`)

### Executar

```bash
git clone https://github.com/JGOliveiraQ/projeto-coding-agenda.git
cd projeto-coding-agenda
python projeto.py
```

O arquivo `banco.db` é criado na mesma pasta na primeira execução.

### Linux

Caso o Tkinter não esteja disponível:

```bash
sudo apt install python3-tk
```

## Banco de dados

```sql
CREATE TABLE contatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    email TEXT,
    endereco TEXT
);
```

## Observações

- Os dados ficam apenas na máquina local.
- Para backup, copie o arquivo `banco.db`.
- O arquivo `banco.db` e a pasta `__pycache__/` não devem ser versionados.

## Créditos

Desenvolvido por **Felipe Mitchell Campos Rampos** e **João Guilherme Oliveira Queiroz de Moura**.

---

Projeto acadêmico de introdução a Python, interfaces gráficas e banco de dados.
