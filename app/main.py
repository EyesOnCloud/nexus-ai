from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.db import db, initialize, records, TABLES

@asynccontextmanager
async def lifespan(app):
    initialize()
    yield

app = FastAPI(title='NexusAI', lifespan=lifespan)
root = Path(__file__).parent
app.mount('/static', StaticFiles(directory=root/'static'), name='static')
templates = Jinja2Templates(directory=root/'templates')

@app.get('/health')
def health(): return {'status':'healthy'}

@app.get('/')
def home(request: Request):
    return templates.TemplateResponse(request=request, name='home.html', context={'modules':TABLES, 'counts':{k:len(records(k)) for k in ('customers','orders','tickets','refunds')}})

@app.get('/module/{name}')
def module(request: Request, name: str):
    if name not in TABLES: raise HTTPException(404)
    return templates.TemplateResponse(request=request,name='module.html',context={'modules':TABLES,'name':name,'rows':records(name),'columns':('id',)+TABLES[name]})

@app.get('/api/{name}')
def api(name: str):
    if name not in TABLES: raise HTTPException(404)
    return records(name)

@app.post('/tickets')
def ticket(customer_id: int=Form(...), subject: str=Form(...)):
    if not subject.strip() or len(subject)>300: raise HTTPException(422,'Invalid subject')
    with db() as c:
        if not c.execute('SELECT id FROM customers WHERE id=?',(customer_id,)).fetchone(): raise HTTPException(404,'Customer not found')
        c.execute('INSERT INTO tickets(customer_id,subject,status) VALUES(?,?,?)',(customer_id,subject,'open'))
        c.execute('INSERT INTO audit(action,detail) VALUES(?,?)',('ticket_created',subject))
    return RedirectResponse('/module/tickets',303)
