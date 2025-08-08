from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/users")
async def recevoir_donnees(request: Request):
    data = await request.json()
    print(data)
    return{"message":"Données reçues", "data": data}