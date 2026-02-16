from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import boto3
import uuid
from model import predict_anomaly
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table_name = 'LoginLogs'

class LoginRequest(BaseModel):
    username: str
    password: str
    ip_address: str
    device: str

@app.post("/login")
async def login(request: LoginRequest):
    timestamp = datetime.utcnow().isoformat()
    hour = datetime.utcnow().hour
    
    prediction = predict_anomaly(request.ip_address, hour, request.device)
    
    log_id = str(uuid.uuid4())
    
    try:
        table = dynamodb.Table(table_name)
        table.put_item(
            Item={
                'log_id': log_id,
                'username': request.username,
                'ip_address': request.ip_address,
                'device': request.device,
                'timestamp': timestamp,
                'hour': hour,
                'prediction': prediction
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return {
        "message": "Login successful",
        "prediction": prediction,
        "log_id": log_id
    }

@app.get("/logs")
async def get_logs():
    try:
        table = dynamodb.Table(table_name)
        response = table.scan()
        return {"logs": response['Items']}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Login Anomaly Detection API"}