from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from db import database, users

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.post("/users")
async def recevoir_donnees(request: Request):
    data = await request.json()
    nickname = data.get("nickname")
    pays = data.get("pays")

    query = users.insert().values(nickname=nickname, pays=pays)

    last_id = await database.execute(query)

    print(data)
    return{
        "message":"Utilisateur ajouté !",
        "id":last_id,
        "nickname": nickname,
        "pays": pays,
         "data": data
         }