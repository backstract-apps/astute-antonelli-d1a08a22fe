

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e6ead552d5224e03bb2db767069825aa-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM1MDEzODMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNlY2ViLTY1MDEtNzdiNC1iOWQzLTNkNDM5OTdiYTM2MSJdfSwicnciOnsibnMiOlsiMDE5Y2VjZWItNjUwMS03N2I0LWI5ZDMtM2Q0Mzk5N2JhMzYxIl19fSwicmlkIjoiZmEzZDFjZDktODljYi00OWQ1LTgzNmUtZDQxMjFkNTkyNWM1In0.yTJLN6OKs0PcqigRf4CsxlQmDG3aKrstwy49R73cYlOCfFsGAv00LFMgBm0GH7eeV1kXH1ZL7p4LPBKRHCUyCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

