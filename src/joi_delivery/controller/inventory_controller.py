from http import HTTPStatus

from fastapi import APIRouter, Query, HTTPException, Depends
from .models import InventoryHealthResponse
from ..dependencies import get_inventory_service
from ..service.inventory_service import InventoryService

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/health", response_model=InventoryHealthResponse)
def fetch_store_inventory_health(store_id: str = Query(..., alias="store_id", description="Store ID"), inventory_service: InventoryService = Depends(get_inventory_service)):
    inventory_details = inventory_service.get_inventory_details(store_id)
    if inventory_details is None:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND.value, detail=f"Store {store_id} not found")
    return inventory_details