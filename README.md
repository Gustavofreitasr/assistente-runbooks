# assistente-runbooks

Laboratório DevOps em construção: uma API que consulta runbooks, usada para praticar Docker, CI/CD, Kubernetes e IA.

## Objetivo

Um runbook é um passo a passo para resolver um problema conhecido. Esta API recebe um termo e mostra em quais runbooks ele aparece.

A aplicação é simples de propósito: o foco do estudo é o que vem em volta dela, como empacotar, testar, publicar e operar.

> Todos os runbooks são fictícios. O projeto não usa dados reais de empresas.

## Estado atual

| Fase | Conteúdo | Situação |
|---|---|---|
| 1. API | FastAPI, busca nos arquivos `.md` e testes com pytest | Pronta |
| 2. Docker | Imagem sem root, healthcheck e Docker Compose | Pronta |
| 3. CI/CD | GitHub Actions: testes em pull requests e, na `main`, testes, build da imagem, verificação do `/health` em um contêiner e publicação no ghcr.io, só se tudo passar | Pronta |
| 4. Kubernetes | Execução da API em um cluster | **Não iniciada** |
| 5. IA | Respostas com apoio de IA a partir dos runbooks | **Não iniciada** |

Hoje a busca é por texto simples: não há IA nem banco de dados. A API também não está implantada em nenhum ambiente e só roda localmente.

## Como rodar

Execute os comandos na raiz do projeto.

### Com Docker

Requer Docker com o Compose.

```powershell
docker compose up --build -d
```

Para parar:

```powershell
docker compose down
```

### Sem Docker

Requer Python; o projeto foi testado com a versão 3.14. Comandos para Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m fastapi dev app/main.py
```

No Linux ou macOS, troque `.venv\Scripts\python` por `.venv/bin/python`.

## Rotas

Com a API rodando, a documentação interativa fica em http://localhost:8000/docs.

| Rota | O que faz |
|---|---|
| `GET /health` | Informa se a API está no ar |
| `GET /buscar?q=termo` | Procura o termo nos runbooks |

Exemplo: http://localhost:8000/buscar?q=mfa

```json
{
  "termo": "mfa",
  "resultados": [
    {
      "arquivo": "vpn-nao-conecta.md",
      "trechos": [
        "- **Falha de autenticação:** confira usuário, senha expirada e o código do segundo fator (MFA)."
      ]
    }
  ]
}
```

Se nada for encontrado, `resultados` vem vazio. Sem um termo, a API responde com o erro 422.

## Como testar

Com o ambiente virtual criado na seção "Sem Docker":

```powershell
.venv\Scripts\python -m pytest -v
```

Os testes cobrem o `/health`, uma busca com resultado e uma sem resultado. Não é preciso iniciar a API antes.

## Estrutura de pastas

```text
assistente-runbooks/
├── .github/
│   └── workflows/
│       └── ci.yml               # testes, verificação do /health e publicação da imagem
├── app/
│   └── main.py                  # API: rotas /health e /buscar
├── runbooks/                    # runbooks fictícios em Markdown
│   ├── certificado-vencendo.md
│   └── vpn-nao-conecta.md
├── tests/
│   └── test_api.py              # testes da API
├── .dockerignore                # o que não é enviado ao Docker
├── .gitignore                   # o que não vai para o Git
├── CLAUDE.md                    # regras para o assistente Claude Code
├── compose.yaml                 # inicia a API na porta 8000
├── Dockerfile                   # receita da imagem
├── LICENSE                      # licença MIT
├── README.md
└── requirements.txt             # dependências Python
```

## Limitações conhecidas

- A busca diferencia acentos: `diagnostico` não encontra `diagnóstico`.
- O termo é procurado como texto exato; várias palavras só são encontradas juntas e na mesma ordem.
- Os runbooks ficam dentro da imagem Docker. Ao alterá-los, é preciso construí-la de novo.
- As versões das dependências não estão fixadas.
- O pytest também é instalado na imagem, embora só seja usado nos testes.
