from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

# Import all models so Base knows about them
from models import User, Destination, Gem, Bookmark, Trip

app = FastAPI(title="Roamly API", version="1.0.0")

# CORS -- allows React frontend to talk to this backend
app.add_middleware(
 CORSMiddleware,
 allow_origins=["http://localhost:3000"], # React runs here
 allow_credentials=True,
 allow_methods=["*"],
 allow_headers=["*"],
)

# Create all tables on startup
Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
 return {
 "message": "Welcome to Roamly API",
 "version": "1.0.0",
 "status": "running"
 }

@app.get("/health")
def health():
 return {"status": "healthy"}

