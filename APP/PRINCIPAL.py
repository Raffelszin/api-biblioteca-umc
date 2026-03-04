import sys
import os

pasta_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(pasta_raiz)

from fastapi import FastAPI, HTTPException
from APP.CARACTERISTICAS import Autor, Livro
from APP.REPOSITORIO import autores_db, livros_db

app = FastAPI(title="API Biblioteca UMC - Exercício 2")

@app.post("/api/autores")
def cadastrar_autor(autor: Autor):
    for a in autores_db:
        if a.id == autor.id:
            raise HTTPException(status_code=400, detail="Autor com este ID já existe.")
    autores_db.append(autor)
    return autor

@app.get("/api/autores")
def listar_autores():
    return autores_db

@app.get("/api/autores/{id_autor}/livros")
def listar_livros_do_autor(id_autor: int):
    autor_existe = any(a.id == id_autor for a in autores_db)
    if not autor_existe:
        raise HTTPException(status_code=404, detail="Autor não encontrado.")
    
    livros_filtrados = [livro for livro in livros_db if livro.id_autor == id_autor]
    return livros_filtrados

@app.post("/api/livros")
def cadastrar_livro(livro: Livro):
    for l in livros_db:
        if l.id == livro.id:
            raise HTTPException(status_code=400, detail="Livro com este ID já existe.")
    
    autor_existe = any(a.id == livro.id_autor for a in autores_db)
    if not autor_existe:
        raise HTTPException(status_code=404, detail="Erro: O autor informado não está cadastrado.")

    livros_db.append(livro)
    return livro

@app.get("/api/livros/{id}")
def ver_detalhes_livro(id: int):
    for livro in livros_db:
        if livro.id == id:
            return livro
    raise HTTPException(status_code=404, detail="Livro não encontrado.")

@app.put("/api/livros/{id}")
def alterar_livro(id: int, dados_atualizados: Livro):
    for index, livro in enumerate(livros_db):
        if livro.id == id:
            autor_existe = any(a.id == dados_atualizados.id_autor for a in autores_db)
            if not autor_existe:
                raise HTTPException(status_code=404, detail="Erro: O novo autor informado não existe.")
            
            livros_db[index] = dados_atualizados
            return livros_db[index]
            
    raise HTTPException(status_code=404, detail="Livro não encontrado para alteração.")

@app.delete("/api/livros/{id}")
def remover_livro(id: int):
    for index, livro in enumerate(livros_db):
        if livro.id == id:
            del livros_db[index]
            return {"mensagem": "Sucesso: O livro foi removido da biblioteca."}
            
    raise HTTPException(status_code=404, detail="Livro não encontrado.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("APP.PRINCIPAL:app", host="127.0.0.1", port=8000, reload=True)