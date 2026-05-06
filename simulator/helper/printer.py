"""
helper/printer.py
바이탈 사인 측정 결과를 컬러 포맷으로 콘솔에 출력하는 헬퍼.
- _check_alert() : 위험 임계값 초과 여부 판정
- print_vitals() : 환자 + 바이탈 사인 전체 출력
"""
from datetime import datetime

from simulator.common.models import Patient, VitalSigns
from simulator.utils.ranges import ALERT_THRESHOLDS

# ── ANSI 색상 코드 ────────────────────────────────────────────────────────────
_RED    = "\033[91m"
_GREEN  = "\033[92m"
_CYAN   = "\033[96m"
_BOLD   = "\033[1m"
_RESET  = "\033[0m"

# ── 한국어 레이블 매핑 ─────────────────────────────────────────────────────────
_GENDER_KR = {"male": "남", "female": "여"}
_AGE_GROUP_KR = {"child": "소아", "adult": "성인", "elderly": "노인"}
_CONDITION_KR = {
    "cardiac":     "심장질환",
    "respiratory": "호흡기",
    "trauma":      "외상",
    "general":     "일반",
}


def _check_alert(key: str, value: float) -> str:
    """수치가 위험 임계값을 벗어나면 ⚠ ALERT 태그 문자열을 반환합니다."""
    threshold = ALERT_THRESHOLDS.get(key)
    if not threshold:
        return ""
    low, high = threshold.get("low"), threshold.get("high")
    if low is not None and value < low:
        return f"  {_RED}{_BOLD}[⚠ ALERT: 저하]{_RESET}"
    if high is not None and value > high:
        return f"  {_RED}{_BOLD}[⚠ ALERT: 위험]{_RESET}"
    return ""


def print_vitals(patient: Patient, vitals: VitalSigns) -> None:
    """환자 정보와 바이탈 사인을 형식화하여 콘솔에 출력합니다."""
    timestamp    = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    gender_kr    = _GENDER_KR.get(patient.gender, patient.gender)
    age_group_kr = _AGE_GROUP_KR.get(patient.age_group, "")
    condition_kr = _CONDITION_KR.get(patient.condition, patient.condition)

    # ── 헤더 ──────────────────────────────────────────────────────────────────
    print(f"\n{_CYAN}{'='*60}{_RESET}")
    print(f"  {_BOLD}🏥 [{timestamp}] 환자 바이탈 사인{_RESET}")
    print(f"  ID: {patient.patient_id}  |  이름: {patient.name}  |  "
          f"나이: {patient.age}세({age_group_kr})  |  성별: {gender_kr}")
    print(f"  증상분류: {condition_kr}  |  비고: {patient.notes}")
    print(f"{_CYAN}{'-'*60}{_RESET}")

    # ── 바이탈 사인 행 ────────────────────────────────────────────────────────
    rows = [
        ("심박수 (Heart Rate)",          vitals.heart_rate,       "bpm",   "heart_rate"),
        ("수축기 혈압 (Systolic BP)",      vitals.systolic_bp,      "mmHg",  "systolic_bp"),
        ("이완기 혈압 (Diastolic BP)",     vitals.diastolic_bp,     "mmHg",  "diastolic_bp"),
        ("산소포화도 (SpO2)",              vitals.spo2,             "%",     "spo2"),
        ("체온 (Temperature)",            vitals.temperature,      "°C",    "temperature"),
        ("호흡수 (Respiratory Rate)",     vitals.respiratory_rate, "회/분", "respiratory_rate"),
        ("혈당 (Blood Glucose)",          vitals.blood_glucose,    "mg/dL", "blood_glucose"),
        ("의식수준 (GCS Score)",           vitals.gcs_score,        "점/15", "gcs_score"),
        ("통증지수 (Pain Level)",          vitals.pain_level,       "점/10", "pain_level"),
    ]

    for label, value, unit, key in rows:
        alert = _check_alert(key, value)
        color = _RED if alert else _GREEN
        print(f"  {label:<30} {color}{_BOLD}{value:>6}{_RESET} {unit}{alert}")

    print(f"{_CYAN}{'='*60}{_RESET}")

