from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Books(BaseModel):
    title: str
    author: str
    price: Any
    stock: int


class ReadBooks(BaseModel):
    title: str
    author: str
    price: Any
    stock: int
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: int
    book_id: int
    quantity: int
    order_date: Optional[datetime.date]=None


class ReadOrders(BaseModel):
    user_id: int
    book_id: int
    quantity: int
    order_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    full_name: str
    email: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    full_name: str
    email: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostBooks(BaseModel):
    title: str = Field(..., max_length=150)
    author: str = Field(..., max_length=100)
    price: str = Field(..., max_length=100)
    stock: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Union[int, float] = Field(...)
    book_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    order_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutBooksBookId(BaseModel):
    book_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=150)
    author: str = Field(..., max_length=100)
    price: str = Field(..., max_length=100)
    stock: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutOrdersOrderId(BaseModel):
    order_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    book_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    order_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBooksBookIdQueryParams(BaseModel):
    """Query parameter validation for get_books_book_id"""
    book_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetOrdersOrderIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_order_id"""
    order_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteBooksBookIdQueryParams(BaseModel):
    """Query parameter validation for delete_books_book_id"""
    book_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteOrdersOrderIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_order_id"""
    order_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
