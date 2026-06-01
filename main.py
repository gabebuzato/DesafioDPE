from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()
API_URL = "https://testedefensoriapr.pythonanywhere.com/precos"

@app.get("/") # Adicionei essa rota apenas para testar a rota padrão da api
def root():
    return {"status": "ok", "message": "API funcionandp"}

@app.get("/precos/{data_atual}")
def get_precos(data_atual: str):
    try:
        response = requests.get(API_URL, timeout=10) # Timeout para a requisição
        return {
            "data_atual": data_atual,
            "precos": response.json()
        } # Devolve os dados já em json

    except requests.exceptions.HTTPError as erro:
        raise HTTPException(status_code=response.status_code, detail=str(erro)) # dispara uma exceção, recebendo o parâmetro de erro e status code
    
    except Exception as erro:
        raise HTTPException(status_code=500, detail=f"Erro ao acessar API externa: {erro}") # Esse seria o erro caso a api estiver fora do ar ou com alguma inconsistência. Com status code e erro já pré-definidos