"""
utils/loader.py
외부 데이터 소스(JSON 파일)에서 환자 정보를 읽어 도메인 모델로 변환하는 유틸리티.
"""
import json
from pathlib import Path

from simulator.common.models import Patient


def load_patients(path: Path) -> list[Patient]:
    """
    JSON 파일을 읽어 Patient 인스턴스 리스트를 반환합니다.

    JSON 형식:
        { "patients": [ { "patient_id", "name", "age", "gender", "condition", "notes" } ] }
    """
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    return [
        Patient(
            patient_id=p["patient_id"],
            name=p["name"],
            age=p["age"],
            gender=p["gender"],
            condition=p["condition"],
            notes=p.get("notes", ""),
        )
        for p in raw["patients"]
    ]

