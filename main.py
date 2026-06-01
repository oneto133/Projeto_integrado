from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
import secrets
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import psycopg2
from saldo_crud import consulta_saldo_id, ajuste_saldo
from movimentar_crud import movimentar
from extrato_crud import extrato
from filtrar_periodo_crud import extracao_por_periodo
from datetime import datetime

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

def verificar_saldo(valor):
    valor = float(valor)
    saldo = consulta_saldo_id(1)
    if valor > saldo:
        return False

    else:
        return True

def registrar(valor):
    with open("arquivo.csv", "w") as file:
        file.write(str(valor))

def token():
    token = secrets.token_hex(32)
    return token

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request, "title": "Página inicial"})


@app.post("/transferir")
async def transferir(request: Request, valor: float = Form(...)):
    verificar = verificar_saldo(valor)
    id = token()

    if not verificar:
        return {"resposta": "Saldo insuficiente"}
    
    else:
        movimentar(1, -valor)
        return templates.TemplateResponse("extrato.html", {
            "request": request, "valor": valor, "token": id, "mensagem": "Sua compra foi de " })
    
@app.get("/deposito", response_class=HTMLResponse)
async def depositar(request: Request):
    
    saldo = consulta_saldo_id(1)
    transacoes = extrato(1)
    print(saldo)
    return templates.TemplateResponse("deposito.html", {"request": request, "saldo": f"{saldo:.2f}", "transacoes": transacoes})

@app.post("/ajuste", response_class=HTMLResponse)
async def ajustar(request: Request, valor: float = Form(...)):
    token1 = token()
    movimentar(1, +valor)
    return templates.TemplateResponse("extrato.html", {
        "request": request, "valor": valor, "token": token1, "mensagem": "Seu depósito foi de "
    })

@app.get("/cadastro", response_class=HTMLResponse)
async def cadastro(request: Request):
    return templates.TemplateResponse("cadastro.html", {"request": request, "title": "Cadastro"})


@app.get("/comprar", response_class=HTMLResponse)
async def comprar(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "title": "Comprar"})



@app.get("/filtrar", response_class=HTMLResponse)
async def filtrar_periodo(
    request: Request,
    data_inicio: str,
    data_fim: str
):

    inicio = f"{data_inicio} 00:00:00"
    fim = f"{data_fim} 23:59:59"

    transacoes = extracao_por_periodo(
        1,
        inicio,
        fim
    )

    return templates.TemplateResponse(
        "deposito.html",
        {
            "request": request,
            "title": "Depósito",
            "transacoes": transacoes,
            "saldo": consulta_saldo_id(1)
        }
    )