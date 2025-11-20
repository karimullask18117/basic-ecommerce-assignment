from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlmodel import SQLModel, Field, Session, create_engine, select
from typing import Optional, List
import os, secrets, asyncio
from pydantic import BaseModel
import aiosmtplib
from email.message import EmailMessage

DB_FILE = 'database.db'
engine = create_engine(f'sqlite:///{DB_FILE}', echo=False)

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = ''
    price: float
    sku: Optional[str] = None
    image: Optional[str] = None

class OrderItem(SQLModel):
    product_id: int
    qty: int

class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    items_json: str
    total: float

class SendOTPPayload(BaseModel):
    email: str

class VerifyOTPPayload(BaseModel):
    email: str
    otp: str

app = FastAPI(title='Basic Ecommerce Backend')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

# Serve a minimal static frontend so the app can run without Node/npm
app.mount('/static', StaticFiles(directory='static'), name='static')


@app.get('/')
def root():
    # serve the static index.html
    return FileResponse('static/index.html')

# In-memory store for OTPs (for demo only)
otps = {}

@app.on_event('startup')
def on_startup():
    SQLModel.metadata.create_all(engine)
    # seed products if empty
    with Session(engine) as session:
        cnt = session.exec(select(Product)).all()
        if not cnt:
            session.add_all([
                Product(name='Red Sneakers', description='Comfortable shoes', price=59.99, sku='RS-001'),
                Product(name='Blue Hoodie', description='Warm and cozy', price=39.99, sku='BH-002'),
                Product(name='Wireless Mouse', description='Ergonomic mouse', price=24.99, sku='WM-003'),
            ])
            session.commit()

@app.get('/products', response_model=List[Product])
def get_products():
    with Session(engine) as session:
        return session.exec(select(Product)).all()

@app.post('/send-otp')
async def send_otp(payload: SendOTPPayload):
    code = secrets.token_hex(2)  # 4 hex chars
    otps[payload.email] = code
    # try to send email via SMTP if configured
    smtp_host = os.getenv('SMTP_HOST')
    if smtp_host:
        msg = EmailMessage()
        msg['Subject'] = 'Your OTP'
        msg['From'] = os.getenv('SMTP_FROM', 'no-reply@example.com')
        msg['To'] = payload.email
        msg.set_content(f'Your OTP is: {code}')
        try:
            await aiosmtplib.send(msg, hostname=smtp_host, port=int(os.getenv('SMTP_PORT','587')),
                                 username=os.getenv('SMTP_USER'), password=os.getenv('SMTP_PASS'), start_tls=True)
        except Exception as e:
            print('SMTP send failed', e)
    else:
        print(f'[DEV] OTP for {payload.email}: {code}')
    return {'ok': True}

@app.post('/verify-otp')
async def verify_otp(payload: VerifyOTPPayload):
    real = otps.get(payload.email)
    if real and payload.otp == real:
        otps.pop(payload.email, None)
        return {'ok': True}
    raise HTTPException(status_code=400, detail='Invalid OTP')

class CreateOrderPayload(BaseModel):
    email: str
    items: List[OrderItem]
    total: float

@app.post('/orders')
async def create_order(p: CreateOrderPayload):
    import json
    order = Order(email=p.email, items_json=json.dumps([i.dict() for i in p.items]), total=p.total)
    with Session(engine) as session:
        session.add(order)
        session.commit()
        session.refresh(order)
        order_id = order.id
    # send order confirmation via email (if configured) or log
    await send_order_email(order)
    return {'id': order_id}

async def send_order_email(order: Order):
    smtp_host = os.getenv('SMTP_HOST')
    body = f'Order #{order.id}\nEmail: {order.email}\nTotal: {order.total}\nItems: {order.items_json}'
    if smtp_host:
        msg = EmailMessage()
        msg['Subject'] = f'Order Confirmation #{order.id}'
        msg['From'] = os.getenv('SMTP_FROM','no-reply@example.com')
        msg['To'] = order.email
        msg.set_content(body)
        try:
            await aiosmtplib.send(msg, hostname=smtp_host, port=int(os.getenv('SMTP_PORT','587')),
                                 username=os.getenv('SMTP_USER'), password=os.getenv('SMTP_PASS'), start_tls=True)
        except Exception as e:
            print('SMTP send failed', e)
    else:
        print('[DEV] Order email content:\n', body)

