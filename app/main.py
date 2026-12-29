from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, Query

PASTA_RUNBOOKS = Path(__file__).resolve().parent.parent / "runbooks"

app = FastAPI(title="Assistente de Runbooks")


@app.get("/health")
def health():
    return {"status": "ok"}


# O pattern \S exige ao menos um caractere visível: um termo vazio encontraria todas as linhas.
@app.get("/buscar")
def buscar(q: Annotated[str, Query(pattern=r"\S")]):
    termo = q.strip().casefold()
    resultados = []
    for arquivo in sorted(PASTA_RUNBOOKS.glob("*.md")):
        linhas = arquivo.read_text(encoding="utf-8").splitlines()
        trechos = [linha.strip() for linha in linhas if termo in linha.casefold()]
        if trechos:
            resultados.append({"arquivo": arquivo.name, "trechos": trechos})
    return {"termo": q, "resultados": resultados}
