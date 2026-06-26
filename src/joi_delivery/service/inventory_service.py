from .store_service import StoreService
from ..controller.models import InventoryHealthResponse
from typing import Optional

class InventoryService:
    def __init__(self, store_service: StoreService):
        self.store_service = store_service
    
    def get_inventory_details(self, store_id: str) -> Optional[InventoryHealthResponse]:
        store = self.store_service.get_store_by_id(store_id)
        if store is None:
            return None

        inventory = self.store_service.get_store_products(store_id)
        summary = self.store_service.store_product_summary(inventory)
        return {
         'store_id': store.outlet_id,
         'store_name': store.name,
         'products': inventory,
         'summary': summary
        }
    