

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3297c4789b7d4b59805822bd32eb8aab-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwNjY2ODQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0YTM3LWZiMDEtN2E4Yy1iODAyLTQ2ODEzNmFkYzYyOSJdfSwicnciOnsibnMiOlsiMDE5ZDRhMzctZmIwMS03YThjLWI4MDItNDY4MTM2YWRjNjI5Il19fSwicmlkIjoiYmMyOWQxMzctNWY2Yi00ZjBkLTljYjgtYmJmMTgzZTBmM2M5In0.xnGGc_Fe9w2VEEIIsx9RUrJGp2BdecYnlukORF1pp0qVnPM77V1l05sBnhYqbizNk-LEBXIa8s17kk7rtbidDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

