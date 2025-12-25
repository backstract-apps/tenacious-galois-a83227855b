from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WatchPartyRooms(BaseModel):
    host_id: Optional[int]=None
    room_code: Optional[str]=None
    video_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadWatchPartyRooms(BaseModel):
    host_id: Optional[int]=None
    room_code: Optional[str]=None
    video_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RoomParticipants(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    is_camera_enabled: Optional[int]=None
    is_speaking: Optional[int]=None
    joined_at_dt: Optional[Any]=None


class ReadRoomParticipants(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    is_camera_enabled: Optional[int]=None
    is_speaking: Optional[int]=None
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ChatMessages(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    message_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadChatMessages(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    message_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWatchPartyRooms(BaseModel):
    host_id: Optional[int]=None
    room_code: Optional[str]=None
    video_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoomParticipants(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    is_camera_enabled: Optional[int]=None
    is_speaking: Optional[int]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRoomParticipantsId(BaseModel):
    id: int = Field(...)
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    is_camera_enabled: Optional[int]=None
    is_speaking: Optional[int]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatMessages(BaseModel):
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    message_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatMessagesId(BaseModel):
    id: int = Field(...)
    room_id: Optional[int]=None
    user_id: Optional[int]=None
    message_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWatchPartyRoomsId(BaseModel):
    id: int = Field(...)
    host_id: Optional[int]=None
    room_code: Optional[str]=None
    video_url: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWatchPartyRoomsIdQueryParams(BaseModel):
    """Query parameter validation for get_watch_party_rooms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRoomParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_room_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWatchPartyRoomsIdQueryParams(BaseModel):
    """Query parameter validation for delete_watch_party_rooms_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRoomParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for get_room_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
