from fastapi import APIRouter, Depends, HTTPException, status
from supabase import create_client
from fastapi import UploadFile, File, Form
import os
from config.database import supabase
from typing import List
from pathlib import Path
import shutil



router = APIRouter(
    prefix = "/emailvalidate"
)

@router.get("/{email_validate}")
async def validate_email(email_validate:str):
        result = supabase.table("Users").select("id").eq("email", email_validate).execute()

        print(len(result.data))
        if len(result.data)==0:
             return {"Response":""}
        else:
             return  {"Response":"Account Already exist"}


