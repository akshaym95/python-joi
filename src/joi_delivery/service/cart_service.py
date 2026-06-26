from typing import Optional

from ..controller.models import AddProductRequest, CartProductInfo, RemoveProductRequest
from ..domain.cart import Cart
from ..domain.user import User
from ..service.product_service import ProductService
from ..service.user_service import UserService
from fastapi import HTTPException
from http import HTTPStatus



class CartService:
    def __init__(self, user_service: UserService, product_service: ProductService, cart_for_users: dict):
        self.user_service = user_service
        self.product_service = product_service
        self.user_carts = cart_for_users

    def add_product_to_cart_for_user(self, add_product_request: AddProductRequest) -> CartProductInfo:
        user = self.user_service.fetch_user_by_id(add_product_request.user_id)
        cart = self.fetch_cart_for_user(user)
        product = self.product_service.get_product(add_product_request.product_id, add_product_request.outlet_id)
        cart.products.append(product)

        result = CartProductInfo(cart=cart.to_json(), product=product.to_json(), selling_price=product.selling_price)
        return result

    def get_cart_for_user(self, user_id: str) -> Optional[Cart]:
        user = self.user_service.fetch_user_by_id(user_id)
        return self.fetch_cart_for_user(user)

    def fetch_cart_for_user(self, user: User) -> Optional[Cart]:
        if user is None:
            return None
        return self.user_carts.get(user.user_id)
    
    def remove_product_from_cart(self, remove_product_request: RemoveProductRequest) -> Optional[Cart]:
        user = self.user_service.fetch_user_by_id(remove_product_request.user_id)
        if not user:
            raise HTTPException(status_code=HTTPStatus.NOT_FOUND.value, detail="User not found")
        cart = self.fetch_cart_for_user(user)
        if cart is None:
            raise HTTPException(status_code=HTTPStatus.NOT_FOUND.value, detail="Cart not found")
        product_in_cart = [p for p in cart.products if p.product_id == remove_product_request.product_id]
        if not product_in_cart:
            raise HTTPException(status_code=HTTPStatus.NOT_FOUND.value, detail="Product not in cart")
        cart.products.remove(product_in_cart[0])
        return cart

