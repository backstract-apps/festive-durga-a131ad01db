

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-57bce93637274b1a9577f852c9054014-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODEzNTM3MzMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjMGY0LWQyMDEtN2JmYi1hNTA5LTk2OWU0ZjkyMGUyOSJdfSwicnciOnsibnMiOlsiMDE5ZWMwZjQtZDIwMS03YmZiLWE1MDktOTY5ZTRmOTIwZTI5Il19fSwicmlkIjoiNzRhOTMwMzYtZDlmMC00ZDExLWEwZDItYTA4NjgyZjc0ZWUzIn0.Y5Mocvxu2rbUkcA9GDxyN9ddFF_3pdhSefQfVBvcGRqDM5xCibHVZL1ip3im08wxxgKjR-rx7-a6PxV1yJfPDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

