from fastapi import FastAPI, HTTPException, status, Query
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

from app.models import UserCreate, UserUpdate, UserOut
from app.crud import (
    create_user, get_user_by_id, update_user, delete_user, list_users, init_index
)

app = FastAPI(title="FastAPI + MongoDB CRUD", version="1.0")

@app.on_event("startup")
async def startup_event():
    await init_index()

@app.post("/users", response_model=UserOut, status_code=201)
async def create(user: UserCreate):
    user_dict = await create_user(user)
    if not user_dict:
        raise HTTPException(status_code=409, detail="E-mail já cadastrado.")
    return user_dict

@app.get("/users", response_model=list[UserOut])
async def read_users(
    q: str = Query(None, description="Busca por nome"),
    min_age: int = Query(None, ge=0),
    max_age: int = Query(None, ge=0),
    is_active: bool = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    users = await list_users(q, min_age, max_age, is_active, page, limit)
    return users

@app.get("/users/{user_id}", response_model=UserOut)
async def read_user(user_id: str):
    user, err = await get_user_by_id(user_id)
    if err == "invalid":
        raise HTTPException(status_code=400, detail="ID inválido.")
    if err == "not_found":
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return user

@app.put("/users/{user_id}", response_model=UserOut)
async def update(user_id: str, user: UserUpdate):
    updated, err = await update_user(user_id, user)
    if err == "invalid":
        raise HTTPException(status_code=400, detail="ID inválido.")
    if err == "not_found":
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    if err == "duplicate":
        raise HTTPException(status_code=409, detail="E-mail já cadastrado.")
    if err == "empty":
        raise HTTPException(status_code=400, detail="Nenhum dado para atualizar.")
    return updated

@app.delete("/users/{user_id}", status_code=204)
async def delete(user_id: str):
    result = await delete_user(user_id)
    if result == "invalid":
        raise HTTPException(status_code=400, detail="ID inválido.")
    if result == "not_found":
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return JSONResponse(status_code=204)