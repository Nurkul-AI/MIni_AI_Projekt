from contextlib import asynccontextmanager


from fastapi import FastAPI, Body, Request

from db import Base, get_user_requests, add_requests_data
from Ai_Client import get_answer_from_gemini
from db import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print('все таблицы созданы')
    yield

app = FastAPI(
    title='Нуркулдун ииси',
    lifespan=lifespan)


@app.get("/request")
def get_my_requests(request: Request):
    user_ip_address = request.client.host
    print(f"{user_ip_address}")
    user_requests =get_user_requests(ip_address=user_ip_address)
    return user_requests


@app.post("/request")
def send_prompt(
        request: Request,
        prompt: str = Body(embed=True)
):
    user_ip_address = request.client.host
    answer = get_answer_from_gemini(prompt)
    add_requests_data(
        ip_address=user_ip_address,
        prompt=prompt,
        response=answer,
    )
    return {'answer': answer}