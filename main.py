from fastapi import FastAPI, Depends
import models
from database import Base, engine, get_db
import uvicorn
from schema import ContactSchema
from sqlalchemy.orm import Session

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.post('/contact_form')
def contact_form(payload:ContactSchema, db:Session = Depends(get_db)):
    db.add(models.Contact(**payload.model_dump()))
    db.commit()
    return {'message': 'Contact added Sucessfully'}


if __name__ == '__main__':
    uvicorn.run('main:app', host='localhost', port=8000, reload=True)