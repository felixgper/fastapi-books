from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title= "API DE LIBROS")

class Libro(BaseModel):
    id: int
    title: str
    author: str
    year: int
    available: bool
    
list_books = []

@app.get("/books")
async def get_books():
    if not list_books:
        return {"ERROR": "NO HAY LIBROS REGISTRADOS"}
    return list_books

@app.get("/books/{id}")
async def get_books(id: int):
    existing = search_id(id)
    if existing is None:
        raise HTTPException(status_code= 404, detail= "NO SE ENCONTRO LIBRO")
    return existing

@app.post("/books")
async def post_books(libro : Libro):
    book_existing = search_id(libro.id)
    if book_existing is not None:
        raise HTTPException(status_code= 409, detail= "EL ID YA EXISTE")
    list_books.append(libro)
    return libro

@app.put("/books/{id}")
async def put_books(id: int, libro : Libro):
    
    found = False
    
    for index, value in enumerate(list_books):
        if value.id == id:
            list_books[index] = libro
            found = True
            return {"message": "Libro Actualizado",
                    "Book updated": libro}
            
    if not found:        
        raise HTTPException(status_code= 409, detail= "ID NO EXISTE PARA ACTUALIZAR")

@app.delete("/books/{id}")
async def delete_books(id: int):
    
    found = False
    
    for index, value in enumerate(list_books):
        if value.id == id:
            del list_books[index]
            found = True
            return {"message" : "Libro eliminado"}
    
    if not found:
        raise HTTPException(status_code= 404, detail=  "ID NO ENCONTRADO")

def search_id(id: int):
    for libro in list_books:
        if libro.id == id:
            return libro
    return None