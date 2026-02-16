# Cloud-Based Login Activity Monitoring and ML-Based Anomaly Detection System

## Tech Stack
- Frontend: React
- Backend: FastAPI (Python)
- Database: AWS DynamoDB
- ML Model: Scikit-Learn (Isolation Forest)
- Cloud: AWS

## Features
- User login with metadata capture (IP, timestamp, device)
- ML-based anomaly detection using Isolation Forest
- Real-time admin dashboard
- Cloud database integration with DynamoDB

## How to Run Locally

### Backend
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm start
```

## AWS Services Used
- DynamoDB: Storing login logs
- IAM: Role management
- S3: Storage bucket
