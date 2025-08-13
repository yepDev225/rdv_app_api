from fastapi import FastAPI, HTTPException, Body, Path
from database.deps import db_dependency
from creud.creud_rdv import create_rdv, get_rdvs, get_rdv_by_id, update_rdv, delete_rdv
from database.database import init_db
from starlette import status
from schema.rdv_schema import RdvRequest, RdvEditRequest, RdvResponse
from typing import List
from schema.rdv_schema import RdvType
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

origins = [
    "http://127.0.0.1:5500/"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
    
)
@app.on_event("startup")
def db_lancer():
    init_db()

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

@app.get("/rdvs", status_code=status.HTTP_200_OK, response_model=List[RdvResponse])
async def get_rdvs_async(db: db_dependency):
    rdvs = get_rdvs(db)
    return rdvs

@app.get("/rdv/type", status_code=status.HTTP_200_OK, response_model=List[RdvType])
async def get_types_of_rdv():
    return RdvType.get_types()


@app.get("/rdv/{rdv_id}", status_code=status.HTTP_200_OK, response_model=RdvResponse)
async def get_one_rdv_by_id(db: db_dependency, rdv_id:int = Path(gt=0)):
    rdv =  get_rdv_by_id(db, rdv_id)
    if not rdv:
        raise HTTPException(status_code=404, detail="rdv not found")
    return rdv

@app.post("/create_rdv", status_code=status.HTTP_201_CREATED)
async def create_rdv_async(db: db_dependency, rdv: RdvRequest):
    try:
        new_rdv = create_rdv(db, rdv)
    except ValueError as e:
        raise HTTPException(status_code=404, detail= str(e))

    

@app.put("/edit_rdv/{rdv_id}", status_code=status.HTTP_204_NO_CONTENT)
async def edit_rdv(db: db_dependency, rdv_id: int = Path(gt=0), rdv: RdvEditRequest = Body(...)):
    try:
        new_rdv = update_rdv(db, rdv_id, rdv)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    
@app.delete("/delete_rdv/{rdv_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_rdv(db: db_dependency, rdv_id: int = Path(gt=0)):
    try:
        delete_obj = delete_rdv(db, rdv_id)
    except ValueError as e: 
        raise HTTPException(status_code=404, detail=str(e))
