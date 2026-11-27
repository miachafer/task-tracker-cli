# Notas de aprendizado: Task Tracker

Anotações das dúvidas que tive ao montar a estrutura do projeto, para consultar quando eu voltar a ele.

---

## 1. Layout `src/`

```
task-tracker/
├── pyproject.toml
├── src/
│   └── task_tracker/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── models.py
│       └── storage.py
└── tests/
```

**Por que `src/`?** Separa o código do pacote do resto do projeto e evita importar, sem querer, arquivos da pasta atual em vez do pacote instalado. É a estrutura recomendada para projetos que podem ser empacotados.

**Consequência:** o Python não enxerga `src/task_tracker` sozinho. É preciso **instalar** o pacote na venv. Sem isso, aparece `No module named task_tracker`.

**Camadas** (uma responsabilidade por arquivo):

| Arquivo      | Responsabilidade                                   |
|--------------|----------------------------------------------------|
| `cli.py`     | Lê os argumentos e mostra mensagens ao usuário     |
| `models.py`  | `Task` (uma tarefa) e `Tracker` (a coleção/regras) |
| `storage.py` | Lê e grava o arquivo JSON                          |

O `Tracker` não deve saber nada sobre arquivos. Só o `storage.py` mexe no JSON.

---

## 2. `pyproject.toml`

Arquivo central de configuração do projeto: metadados, dependências, sistema de build, comandos instaláveis e configuração de ferramentas. Substitui `setup.py`, `setup.cfg` e afins.

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "task-tracker"
version = "0.1.0"
requires-python = ">=3.10"
```

- **`[build-system]`**: diz ao `pip` qual ferramenta usa para empacotar o projeto.
  - `requires`: o que precisa existir só para fazer o build.
  - `build-backend`: o módulo que faz o empacotamento. Aqui, `setuptools`, que detecta a pasta `src/` sozinho.
- **`[project]`**: nome, versão e versão mínima do Python.
- O **nome do projeto** pode ter hífen (`task-tracker`). O **nome do pacote** (pasta dentro de `src/`) não pode (`task_tracker`), porque hífen não é válido em imports.

### Para instalar

Na raiz do projeto, com a venv ativa:

```bash
pip install -e .
```

O `-e` (editable) faz as alterações no código valerem na hora, sem reinstalar.

### Para criar um comando de terminal (ainda não fiz)

```toml
[project.scripts]
task-cli = "task_tracker.cli:main"
```

Significa: "o comando `task-cli` chama a função `main()` do módulo `task_tracker.cli`". Depois de reinstalar, `task-cli add "..."` passa a funcionar.

---

## 3. `__init__.py`

Marca a pasta como um **pacote importável**. Pode ficar vazio. Também pode definir a "cara pública" do pacote (por exemplo, `__version__`).

## 4. `__main__.py`

Define o que roda quando o pacote é executado com `python -m task_tracker`. É o **ponto de entrada**.

```python
from task_tracker.cli import main

if __name__ == "__main__":
    main()
```

Linha por linha:

- `from task_tracker.cli import main`: traz a função `main` do arquivo `cli.py` para este arquivo.
- `if __name__ == "__main__":`: todo arquivo tem a variável automática `__name__`. Ela vale `"__main__"` quando o arquivo é **executado** e vale o nome do módulo quando é apenas **importado**. O `if` evita que importar o arquivo dispare o programa sem querer.
- `main()`: chama a função. É aqui que o programa começa.

**`main()` não é especial.** É só uma convenção de nome para "onde o programa começa". Eu precisei escrevê-la em `cli.py`.

**Por que separar `__main__.py` e `cli.py`?** O `main()` fica reaproveitável (pelo comando `task-cli` e pelos testes), e o `__main__.py` fica minúsculo.

---

## 5. O que o `-m` faz

```bash
python3 src/task_tracker/cli.py   # executa um ARQUIVO, pelo caminho
python3 -m task_tracker           # executa um MÓDULO/PACOTE, pelo nome
```

`-m` = *module*. O Python procura o nome nos lugares onde sabe buscar pacotes (pasta atual e pacotes instalados na venv). Se for um pacote, executa o `__main__.py` dele.

**Vantagens:** os imports internos funcionam direito, não dependo de caminhos e é o mesmo mecanismo de `python -m venv` e `python -m pip`.

---

## 6. Fluxo completo de execução

```
python -m task_tracker
        │
        ▼
Python acha  task_tracker/__main__.py  e executa
        │
        ▼
__main__.py importa  main  de  cli.py
        │
        ▼
__name__ == "__main__"  →  main() é chamada
```

---

## 7. Decisões de design: `Task` e `Tracker`

- **`Task`**: guarda os campos (`id`, `description`, `status`, `createdAt`, `updatedAt`). Deve saber se converter para dicionário e ser criada a partir de um. Ao mudar de status ou descrição, atualiza o `updatedAt`. O `@dataclass` ajuda aqui.
- **`Tracker`**: guarda a coleção e as operações (adicionar, buscar por ID, atualizar, remover, filtrar). É o dono da geração de IDs.
- **Pontos para pensar:**
  - O que acontece com os IDs se eu apagar uma tarefa do meio e adicionar outra?
  - ID inexistente: retornar `None` ou lançar uma exceção própria (`TaskNotFoundError`)?
  - `list` ou `dict` (indexado por ID) para guardar as tarefas?

---

## 8. Erros que já encontrei

| Erro | Causa | Solução |
|------|-------|---------|
| `No module named task_tracker` | Layout `src/` sem o pacote instalado e sem `pyproject.toml` | Criar o `pyproject.toml` e rodar `pip install -e .` |

---

## Links úteis

- [Enunciado do projeto (roadmap.sh)](https://roadmap.sh/projects/task-tracker)
- [Project layout (Real Python)](https://realpython.com/ref/best-practices/project-layout/)