from pydantic import BaseModel, Field
from typing import List


class AddProductRequest(BaseModel):
    user_id: str = Field(..., description="User ID")
    product_id: str = Field(..., description="Product ID")
    outlet_id: str = Field(..., description="Outlet ID")

class RemoveProductRequest(BaseModel):
    user_id: str = Field(..., description="User ID")
    product_id: str = Field(..., description="Product ID")
    outlet_id: str = Field(..., description="Outlet ID")


class CartProductInfo(BaseModel):
    cart: dict
    product: dict
    selling_price: float | None = None

class HealthSummary(BaseModel):
    total_products: int = Field(..., description="Total products in the store")
    healthy_count: int = Field(..., description="Number of healthy products in the store")
    low_stock_count: int = Field(..., description="Number of products with low stock in the store")

class ProductResponse(BaseModel):
    product_id: str = Field(..., description="ID of the product")
    product_name: str = Field(..., description="name of the product")
    available_stock: int = Field(..., description="available stock count")
    threshold: int = Field(..., description="threshold count")
    status: str = Field(..., description="status of the inventory")


class InventoryHealthResponse(BaseModel):
    store_id: str = Field(..., description="Store ID")
    store_name: str = Field(None, description="Store Name")
    products: List[ProductResponse] = Field(None, description="Products in the store")
    summary: HealthSummary = Field(None, description="Summary of the inventory health")
