API de Integração Aladdin 
    - API desenvolvida em FastAPI que consome dados de uma API externa e retorna-os com informaçoes adicionais

Pré-requisitos
    - Python 3.8+
    - pip

Instalação
    1 - Clone o repositório
        - git clone https://github.com/gabebuzato/DesafioDPE
        - cd DesafioDPE
    
    2 - Crie e ative um ambiente virtual 
        - bash
            - python -m venv venv
        - Windows
            - venv/Scripts/activate
        - Linux/macOS
            - source venv/bin/activate
    
    3 - Instale as dependências
        - pip install fastapi uvicorn requests

Como Rodar
    - Execute, no terminal: uvicorn main:app --reload
    - A api estará disponível na rota: http://127.0.0.1:8000

Documentação 
    - A documentação interativa já é gerada automaticamente pelo FastAPI
    - Na rota: http://127.0.0.1:8000/docs

EndPoints
    - Rota: padrão | método: GET | descrição: rota para verificar se a API está rodadno corretamente
    - Rota: /precos/{data_atual} | descrição: rota que retorna a lista de preços informada pela API externa e a data informada na URL

Exemplo de Requisição:
    - GET: http://127.0.0.1:8000/precos/01-06-2026

Exemplod De Resposta:

{
  "data_atual": "01-06-2026",
  "precos": [
    { "id": 1, "nome": "Triângulo", "tipo": 2, "valor_m2": 4.04 },
    { "id": 2, "nome": "Círculo",   "tipo": 3, "valor_m2": 9.36 },
    { "id": 3, "nome": "Retângulo", "tipo": 4, "valor_m2": 8.34 }
  ]
}