from typing import List, Optional

from ..domain.grocery_product import GroceryProduct


class ProductService:
    def __init__(self, products: List[GroceryProduct]):
        self.products = products

    def get_product(self, product_id: str, outlet_id: str) -> Optional[GroceryProduct]:
        for product in self.products:
            if product.product_id == product_id and product.store and product.store.outlet_id == outlet_id:
                return product
        return None
    def get_products_by_store_id(self, store_id: str) -> List[GroceryProduct]:
        products: List[GroceryProduct] = []
        for product in self.products:
            if product.store and product.store.outlet_id == store_id:
                status = "LOW_STOCK" if product.available_stock <= product.threshold else "HEALTHY"
                products.append(product.to_json()| {'status': status})
        return products

    def get_product_summary(self, products: List[GroceryProduct]) -> dict:
        return {
            "total_products": len(products),
            "healthy_count": len([product for product in products if product['status'] == 'HEALTHY']),
            "low_stock_count": len([product for product in products if product['status'] != 'HEALTHY'])
        }

