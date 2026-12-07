import os
import secrets
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from fastapi import APIRouter, Header, HTTPException
from psycopg import sql
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parents[1] / ".env", interpolate=False)

router = APIRouter(prefix="/api/crud", tags=["CRUD"])


def check_authorization(authorization: str):
    if os.getenv("CRUD_ENABLED") != "1":
        raise HTTPException(403, "CRUD is disabled")

    token = os.getenv("CRUD_API_TOKEN", "")
    if not token or not secrets.compare_digest(
        authorization.encode("utf-8"),
        ("Bearer " + token).encode("utf-8"),
    ):
        raise HTTPException(403, "Unauthorized CRUD request")


def get_connection():
    if os.getenv("CRUD_ENABLED") != "1":
        raise HTTPException(403, "CRUD is disabled")

    expected_user = os.environ["DB_USER"].partition(".")[0]
    expected_schema = os.environ["DB_SCHEMA"]
    conn = psycopg.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        sslmode=os.environ["DB_SSLMODE"],
        connect_timeout=10,
    )
    try:
        db_user, db_schema = conn.execute(
            "SELECT current_user, current_schema()"
        ).fetchone()
        if db_user != expected_user:
            raise HTTPException(403, "DB account mismatch")
        if db_schema != expected_schema:
            raise HTTPException(403, "DB schema mismatch")
    except Exception:
        conn.close()
        raise

    return conn


@router.get("/health")
def crud_health(authorization: str = Header(default='')):
    check_authorization(authorization)
    try:
        with get_connection():
            return {
                "status": "ok",
                "module": "crud",
                "database_connected": True,
            }
    except HTTPException:
        raise
    except (psycopg.Error, KeyError, ValueError):
        raise HTTPException(503, "Database connection failed") from None


class CrudBody(BaseModel):
    content: str = Field(min_length=1, max_length=1000)


@router.post("", status_code=201)
def create_item(body: CrudBody, authorization: str = Header(default='')):
    check_authorization(authorization)
    try:
        with get_connection() as conn:
            table = sql.Identifier(os.environ["DB_SCHEMA"], "crud_test")
            row = conn.execute(
                sql.SQL("""
                    INSERT INTO {} (content)
                    VALUES (%s)
                    RETURNING id, content, created_at
                """).format(table),
                (body.content,),
            ).fetchone()

        return {
            "status": "success",
            "operation": "CREATE",
            "id": row[0],
            "content": row[1],
            "created_at": row[2],
        }
    except HTTPException:
        raise
    except (psycopg.Error, KeyError, ValueError):
        raise HTTPException(503, "Data creation failed") from None

