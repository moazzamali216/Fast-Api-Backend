from fastapi import APIRouter
from models.files_model import FileModel

router = APIRouter(
    prefix = "/files"
)
@router.get("/")
async def fill_table():
    response = FileModel.fill_table()
    return response

@router.get("/filedata/{customer_id}")
async def get_file_data(customer_id:int):
            result =  FileModel.get_file_data(customer_id)
            return result