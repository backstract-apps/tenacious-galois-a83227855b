

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9c3a88828dae40968ed21b45335caba2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2Njc0NjQsInAiOnsicm9hIjp7Im5zIjpbImIxNTcyZTkxLTNjMDktNGU5My04ZjgzLTc1MjI0ODk0OWYzYyJdfSwicnciOnsibnMiOlsiYjE1NzJlOTEtM2MwOS00ZTkzLThmODMtNzUyMjQ4OTQ5ZjNjIl19fSwicmlkIjoiNzE5MGZlODMtMzE4ZS00YjUyLTgxNDEtOTM2NmI5ZDQzZDUwIn0.ItWUx3mbDGTpy6GZfqUta6tPLzJGLd6yMf5QaXijND5gJkk_q_UvjnBokVrzvVPrNQomjCZI-Z0VDornBxvDAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

