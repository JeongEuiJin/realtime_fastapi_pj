"""
helper/generator.py
Patient 정보를 기반으로 현실적인 바이탈 사인 수치를 무작위 생성하는 헬퍼.
"""
import random

from simulator.common.models import Patient, VitalSigns
from simulator.utils.ranges import get_range


def _rand_int(age_group: str, condition: str, key: str) -> int:
    lo, hi = get_range(age_group, condition, key)
    return random.randint(int(lo), int(hi))


def _rand_float(age_group: str, condition: str, key: str, decimals: int = 1) -> float:
    lo, hi = get_range(age_group, condition, key)
    return round(random.uniform(lo, hi), decimals)


def generate_vitals(patient: Patient) -> VitalSigns:
    """
    Patient의 나이대·증상 분류를 반영해 VitalSigns 인스턴스를 생성합니다.
    """
    ag   = patient.age_group
    cond = patient.condition

    return VitalSigns(
        heart_rate=       _rand_int(ag, cond, "heart_rate"),
        systolic_bp=      _rand_int(ag, cond, "systolic_bp"),
        diastolic_bp=     _rand_int(ag, cond, "diastolic_bp"),
        spo2=             _rand_float(ag, cond, "spo2"),
        temperature=      _rand_float(ag, cond, "temperature"),
        respiratory_rate= _rand_int(ag, cond, "respiratory_rate"),
        blood_glucose=    _rand_int(ag, cond, "blood_glucose"),
        gcs_score=        _rand_int(ag, cond, "gcs_score"),
        pain_level=       _rand_int(ag, cond, "pain_level"),
    )

