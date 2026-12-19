# Arduino

Projetos com Arduino desenvolvidos por mim.

## Projetos

| Projeto | Descrição |
|---|---|
| [alo_serial](alo_serial/) | Controle de um LED pela porta serial usando Python. |

## Organização

Cada projeto fica em sua própria pasta, com o nome em `snake_case`. Dentro dela, o sketch tem o **mesmo nome da pasta** (exigência da Arduino IDE), seguido dos arquivos de apoio e de um `README.md`:

```
nome_do_projeto/
├── nome_do_projeto.ino
├── README.md
└── ...
```

Projetos com scripts Python incluem um `requirements.txt`; o ambiente virtual (`.venv`) é criado localmente e não vai para o repositório.
