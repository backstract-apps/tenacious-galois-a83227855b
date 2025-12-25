from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_watch_party_rooms_id(db: Session, id: int):

    query = db.query(models.WatchPartyRooms)
    query = query.filter(and_(models.WatchPartyRooms.id == id))

    watch_party_rooms_one = query.first()

    watch_party_rooms_one = (
        (
            watch_party_rooms_one.to_dict()
            if hasattr(watch_party_rooms_one, "to_dict")
            else vars(watch_party_rooms_one)
        )
        if watch_party_rooms_one
        else watch_party_rooms_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_party_rooms_one": watch_party_rooms_one},
    }
    return res


async def post_watch_party_rooms(db: Session, raw_data: schemas.PostWatchPartyRooms):
    host_id: int = raw_data.host_id
    room_code: str = raw_data.room_code
    video_url: str = raw_data.video_url
    is_public: int = raw_data.is_public
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "host_id": host_id,
        "is_public": is_public,
        "room_code": room_code,
        "video_url": video_url,
        "created_at_dt": created_at_dt,
    }
    new_watch_party_rooms = models.WatchPartyRooms(**record_to_be_added)
    db.add(new_watch_party_rooms)
    db.commit()
    # db.refresh(new_watch_party_rooms)
    watch_party_rooms_inserted_record = new_watch_party_rooms.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "watch_party_rooms_inserted_record": watch_party_rooms_inserted_record
        },
    }
    return res


async def post_room_participants(db: Session, raw_data: schemas.PostRoomParticipants):
    room_id: int = raw_data.room_id
    user_id: int = raw_data.user_id
    is_camera_enabled: int = raw_data.is_camera_enabled
    is_speaking: int = raw_data.is_speaking
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "room_id": room_id,
        "user_id": user_id,
        "is_speaking": is_speaking,
        "joined_at_dt": joined_at_dt,
        "is_camera_enabled": is_camera_enabled,
    }
    new_room_participants = models.RoomParticipants(**record_to_be_added)
    db.add(new_room_participants)
    db.commit()
    # db.refresh(new_room_participants)
    room_participants_inserted_record = new_room_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "room_participants_inserted_record": room_participants_inserted_record
        },
    }
    return res


async def get_chat_messages(db: Session):

    query = db.query(models.ChatMessages)

    chat_messages_all = query.all()
    chat_messages_all = (
        [new_data.to_dict() for new_data in chat_messages_all]
        if chat_messages_all
        else chat_messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_all": chat_messages_all},
    }
    return res


async def put_room_participants_id(
    db: Session, raw_data: schemas.PutRoomParticipantsId
):
    id: int = raw_data.id
    room_id: int = raw_data.room_id
    user_id: int = raw_data.user_id
    is_camera_enabled: int = raw_data.is_camera_enabled
    is_speaking: int = raw_data.is_speaking
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.RoomParticipants)
    query = query.filter(and_(models.RoomParticipants.id == id))
    room_participants_edited_record = query.first()

    if room_participants_edited_record:
        for key, value in {
            "id": id,
            "room_id": room_id,
            "user_id": user_id,
            "is_speaking": is_speaking,
            "joined_at_dt": joined_at_dt,
            "is_camera_enabled": is_camera_enabled,
        }.items():
            setattr(room_participants_edited_record, key, value)

        db.commit()

        # db.refresh(room_participants_edited_record)

        room_participants_edited_record = (
            room_participants_edited_record.to_dict()
            if hasattr(room_participants_edited_record, "to_dict")
            else vars(room_participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"room_participants_edited_record": room_participants_edited_record},
    }
    return res


async def delete_room_participants_id(db: Session, id: int):

    query = db.query(models.RoomParticipants)
    query = query.filter(and_(models.RoomParticipants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        room_participants_deleted = record_to_delete.to_dict()
    else:
        room_participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"room_participants_deleted": room_participants_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_watch_party_rooms_id(db: Session, id: int):

    query = db.query(models.WatchPartyRooms)
    query = query.filter(and_(models.WatchPartyRooms.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        watch_party_rooms_deleted = record_to_delete.to_dict()
    else:
        watch_party_rooms_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_party_rooms_deleted": watch_party_rooms_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_chat_messages(db: Session, raw_data: schemas.PostChatMessages):
    room_id: int = raw_data.room_id
    user_id: int = raw_data.user_id
    message_text: str = raw_data.message_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "room_id": room_id,
        "user_id": user_id,
        "message_text": message_text,
        "created_at_dt": created_at_dt,
    }
    new_chat_messages = models.ChatMessages(**record_to_be_added)
    db.add(new_chat_messages)
    db.commit()
    # db.refresh(new_chat_messages)
    chat_messages_inserted_record = new_chat_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_inserted_record": chat_messages_inserted_record},
    }
    return res


async def put_chat_messages_id(db: Session, raw_data: schemas.PutChatMessagesId):
    id: int = raw_data.id
    room_id: int = raw_data.room_id
    user_id: int = raw_data.user_id
    message_text: str = raw_data.message_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))
    chat_messages_edited_record = query.first()

    if chat_messages_edited_record:
        for key, value in {
            "id": id,
            "room_id": room_id,
            "user_id": user_id,
            "message_text": message_text,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(chat_messages_edited_record, key, value)

        db.commit()

        # db.refresh(chat_messages_edited_record)

        chat_messages_edited_record = (
            chat_messages_edited_record.to_dict()
            if hasattr(chat_messages_edited_record, "to_dict")
            else vars(chat_messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_edited_record": chat_messages_edited_record},
    }
    return res


async def delete_chat_messages_id(db: Session, id: int):

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_messages_deleted = record_to_delete.to_dict()
    else:
        chat_messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_deleted": chat_messages_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_room_participants(db: Session):

    query = db.query(models.RoomParticipants)

    room_participants_all = query.all()
    room_participants_all = (
        [new_data.to_dict() for new_data in room_participants_all]
        if room_participants_all
        else room_participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"room_participants_all": room_participants_all},
    }
    return res


async def get_watch_party_rooms(db: Session):

    query = db.query(models.WatchPartyRooms)

    watch_party_rooms_all = query.all()
    watch_party_rooms_all = (
        [new_data.to_dict() for new_data in watch_party_rooms_all]
        if watch_party_rooms_all
        else watch_party_rooms_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_party_rooms_all": watch_party_rooms_all},
    }
    return res


async def get_chat_messages_id(db: Session, id: int):

    query = db.query(models.ChatMessages)
    query = query.filter(and_(models.ChatMessages.id == id))

    chat_messages_one = query.first()

    chat_messages_one = (
        (
            chat_messages_one.to_dict()
            if hasattr(chat_messages_one, "to_dict")
            else vars(chat_messages_one)
        )
        if chat_messages_one
        else chat_messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_messages_one": chat_messages_one},
    }
    return res


async def get_room_participants_id(db: Session, id: int):

    query = db.query(models.RoomParticipants)
    query = query.filter(and_(models.RoomParticipants.id == id))

    room_participants_one = query.first()

    room_participants_one = (
        (
            room_participants_one.to_dict()
            if hasattr(room_participants_one, "to_dict")
            else vars(room_participants_one)
        )
        if room_participants_one
        else room_participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"room_participants_one": room_participants_one},
    }
    return res


async def put_watch_party_rooms_id(db: Session, raw_data: schemas.PutWatchPartyRoomsId):
    id: int = raw_data.id
    host_id: int = raw_data.host_id
    room_code: str = raw_data.room_code
    video_url: str = raw_data.video_url
    is_public: int = raw_data.is_public
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WatchPartyRooms)
    query = query.filter(and_(models.WatchPartyRooms.id == id))
    watch_party_rooms_edited_record = query.first()

    if watch_party_rooms_edited_record:
        for key, value in {
            "id": id,
            "host_id": host_id,
            "is_public": is_public,
            "room_code": room_code,
            "video_url": video_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(watch_party_rooms_edited_record, key, value)

        db.commit()

        # db.refresh(watch_party_rooms_edited_record)

        watch_party_rooms_edited_record = (
            watch_party_rooms_edited_record.to_dict()
            if hasattr(watch_party_rooms_edited_record, "to_dict")
            else vars(watch_party_rooms_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_party_rooms_edited_record": watch_party_rooms_edited_record},
    }
    return res
