from fastapi import FastAPI , HTTPException, status
from pydantic import BaseModel, Field
from data import products


app = FastAPI()

class ProductCreated(BaseModel):
    name : str = Field(min_length= 1)
    price: float = Field(gt=0)

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreated):
    new_product = {
        "id" : len(products) + 1,
        "name" : product.name,
        "price" : product.price
    }
    
    products.append(new_product)
    
    return {
        "status": "success",
        "message": "Them thanh cong san pham",
        "data": products
    }
    
@app.get("/products")
def getted_products():
    return {
        "status": "success",
        "message": "Lay danh sach thanh cong",
        "data": products
    }
    
@app.delete("/products/{product_id}", status_code= status.HTTP_200_OK)
def del_product(product_id :int):
    for index, value in enumerate(products):
        if value["id"] == product_id:
            deleted_product = products.pop(index)

            return {
                "status": "success",
                "message": "Xoa thanh cong",
                "data": deleted_product
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )