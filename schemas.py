from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppConfig(BaseModel):
    config_key: str
    config_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAppConfig(BaseModel):
    config_key: str
    config_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BlockEvents(BaseModel):
    triggering_app: str
    matched_pattern: str
    action_taken: str
    created_at_dt: Optional[Any]=None


class ReadBlockEvents(BaseModel):
    triggering_app: str
    matched_pattern: str
    action_taken: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FilterEntries(BaseModel):
    value: str
    category: str
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadFilterEntries(BaseModel):
    value: str
    category: str
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBlockEvents(BaseModel):
    triggering_app: str = Field(..., max_length=255)
    matched_pattern: str = Field(..., max_length=100)
    action_taken: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBlockEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    triggering_app: str = Field(..., max_length=255)
    matched_pattern: str = Field(..., max_length=100)
    action_taken: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFilterEntries(BaseModel):
    value: str = Field(..., max_length=100)
    category: str = Field(..., max_length=50)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFilterEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    value: str = Field(..., max_length=100)
    category: str = Field(..., max_length=50)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppConfig(BaseModel):
    config_key: str = Field(..., max_length=100)
    config_value: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppConfigId(BaseModel):
    id: str = Field(..., max_length=100)
    config_key: str = Field(..., max_length=100)
    config_value: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFilterEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_filter_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBlockEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_block_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBlockEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_block_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFilterEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_filter_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppConfigIdQueryParams(BaseModel):
    """Query parameter validation for get_app_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppConfigIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
