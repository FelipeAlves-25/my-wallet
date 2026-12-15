from datetime import date
from fastapi import Request
from fastapi.templating import Jinja2Templates
from pathlib import Path

templates = Jinja2Templates(directory = Path(__file__).parent / "templates")

# Base de dados inserida apenas para teste de layout e de funcionamento
teste = [{"name": "Casa", "qtd": 600, "date": date.today()},
         {"name": "Lazer", "qtd": 300, "date": date.today()}]

def render(request: Request):
    return templates.TemplateResponse(request, "app.html", context={"values_db": teste})

