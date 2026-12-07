from fastapi import FastAPI,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from database import get_db
import models,schemas

app = FastAPI()


@app.get("/home")
def homeees():
    return{
        "message":"All customers are safe"
    }
    
#create customers
@app.post("/categoriess",response_model=schemas.CategoryOut)
def create_Category(data:schemas.CategoryCreate,db:Session=Depends(get_db)):
    category = models.Category(
        name = data.name
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    
    return category


#read all categorys
@app.get("/categoriess",response_model=list[schemas.CategoryOut])
def get_cat(db:Session= Depends(get_db)):
    return db.query(models.Category).all()
    
@app.get("/categories/{cat_id}",response_model=schemas.CategoryOut)
def get_product(cat_id : int ,db: Session = Depends(get_db)):
    product = db.get(models.Category,cat_id)
    if not product:
        raise HTTPException(status_code=404 , detail= "Product not found")
    return product

@app.put("/categories/{cat_id}",response_model=schemas.CategoryOut)
def update_catgory(cat_id :int,data:schemas.CategoryCreate,db:Session= Depends(get_db)):
    category = db.get(models.Category,cat_id)
    if not category:
        raise HTTPException(status_code=404 , detail= "Category not found")
        return category
    category.name = data.name
    
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@app.delete("/categories/{cat_id}",response_model=schemas.CategoryOut)
def del_product(cat_id : int ,db: Session = Depends(get_db)):
    category = db.get(models.Category,cat_id)
    if not category:
        raise HTTPException(status_code=404 , detail= "data deleted succesfully")

    db.delete(category)
    db.commit()
    
    return{
        "message":"delete succesfully"
    }
    
