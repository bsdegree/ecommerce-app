from datetime import datetime

from pydantic import BaseModel, Field

from app.models.order import OrderStatus


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_price: float

    model_config = {"from_attributes": True}


class OrderCreate(BaseModel):
    shipping_address: str = Field(min_length=5)
    shipping_city: str = Field(min_length=2)
    shipping_zip: str = Field(min_length=3)
    shipping_country: str = Field(min_length=2)
    notes: str | None = None


class OrderResponse(BaseModel):
    id: int
    order_number: str
    status: OrderStatus
    total_amount: float
    shipping_address: str
    shipping_city: str
    shipping_zip: str
    shipping_country: str
    notes: str | None
    items: list[OrderItemResponse]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class OrderListResponse(BaseModel):
    items: list[OrderResponse]
    total: int
    page: int
    page_size: int
    pages: int
