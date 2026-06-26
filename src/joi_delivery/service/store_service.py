from ..domain.grocery_store import GroceryStore
from typing import Optional
from .product_service import ProductService
from typing import List


class StoreService:
    def __init__(self, stores: list[GroceryStore], product_service: ProductService):
        self.stores = stores
        self.product_service = product_service
    
    def get_store_by_id(self, store_id: str) -> Optional[GroceryStore]:
        for store in self.stores:
            if store.outlet_id == store_id:
                return store
        return None

    def get_store_products(self, store_id: str) -> Optional[list[dict]]:
        inventory = self.product_service.get_products_by_store_id(store_id)
        return inventory if inventory else []

    def store_product_summary(self, products: List[dict]) -> dict:
        summary = self.product_service.get_product_summary(products)
        return summary if summary else {}
