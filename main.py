from fastapi import FastAPI
from (module) pydantic import JSONResponse
from pydantic import BaseModel
from typing import List
import datetime

#Inicializando com metadados
app = FastAPI (
    title="API UNINASSAU"
    description="Minha primeira API em produção",
    version="1.0.0"
)

#Modelo Pydantic - valida os dados do body automaticamente
class Aluno(BaseModel):
    nome: str
    matricula: str
    nota: float
    
#Banco de dados em memória (para fins didáticos)
alunos_db: List[Aluno] = []

@app.get("/")
def raiz():
    return {"mensagem": "API online!", "hora": datetime.datetime.now() .isoformat() }

@app.get("/status")
def status():
    return {"status": "online", "total_alunos: len(alunos_db)"}

@app.get("/alunos")
def listar_alunos():
    return alunos_db

@app.post("/alunos", status_code=201)
def criar_aluno(aluno: Aluno):
    alunos_db.append(aluno)
    return aluno

@app.get("/alunos/{matricula}")
def buscar_aluno (matricula: str):
    for aluno in alunos_db:
        if aluno.matricula == matricula:
            return aluno
    return JSONResponse(status_code=404, content={"erro": "Aluno não encontrado"})