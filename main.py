from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client
from fastapi import FastAPI
from routes import users
from routes import files
from routes import emailvalidate


url = "https://nfcdjjiyjgtzmnlnawdk.supabase.co"
key = "sb_secret_OnGx7twdLA7waW6Io3-jbQ_pi28ylkc"

supabase = create_client(url, key)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(files.router)
app.include_router(emailvalidate.router)






