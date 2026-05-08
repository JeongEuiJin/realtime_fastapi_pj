"""
scripts/seed_patients.py
data/patients.json 의 환자 정보를 patients 테이블에 적재합니다.
실행: python -m scripts.seed_patients
"""
import asyncio
import json
import os
from datetime import date
from pathlib import Path

import asyncpg

DATA_PATH = Path(__file__).parent.parent / "data" / "patients.json"

DSN = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/postgres",
)

_GENDER_MAP = {"male": "M", "female": "F"}


def _approx_birth_date(age: int) -> date:
    """나이를 받아 대략적인 생년월일을 산출 (정확한 생일 정보가 없을 때 사용)."""
    today = date.today()
    return date(today.year - age, today.month, today.day)


async def seed() -> None:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        raw = json.load(f)

    rows = [
        (
            p["patient_id"],                                  # mrn
            p["name"],
            _GENDER_MAP.get(p["gender"], "O"),
            _approx_birth_date(p["age"]),
        )
        for p in raw["patients"]
    ]

    conn = await asyncpg.connect(DSN)
    try:
        result = await conn.executemany(
            """
            INSERT INTO patients (mrn, name, gender, birth_date)
            VALUES ($1, $2, $3, $4)
            ON CONFLICT (mrn) DO NOTHING
            """,
            rows,
        )
        print(f"✅ 시드 완료 — 총 {len(rows)}건 처리")
        async for record in conn.cursor("SELECT id, mrn, name FROM patients ORDER BY id"):
            print(f"   id={record['id']:>3}  mrn={record['mrn']}  name={record['name']}")
    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(seed())