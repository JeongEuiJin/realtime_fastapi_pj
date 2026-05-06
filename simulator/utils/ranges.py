"""
utils/ranges.py
바이탈 사인 수치 범위 상수 테이블 및 범위 조회 유틸리티.

- BASE_RANGES        : 나이대별 기본 수치 범위
- CONDITION_OVERRIDE : 증상 분류별 델타 보정값
- ALERT_THRESHOLDS   : 위험 알림 임계값
- get_range()        : 나이대 + 증상 → 최종 (min, max) 반환
"""

# ── 나이대별 기본 범위 ────────────────────────────────────────────────────────
BASE_RANGES: dict[str, dict[str, tuple]] = {
    "child": {
        "heart_rate":       (70, 150),
        "systolic_bp":      (80, 120),
        "diastolic_bp":     (50, 80),
        "spo2":             (90.0, 100.0),
        "temperature":      (36.0, 40.5),
        "respiratory_rate": (15, 40),
        "blood_glucose":    (60, 200),
        "gcs_score":        (8, 15),
        "pain_level":       (0, 10),
    },
    "adult": {
        "heart_rate":       (50, 130),
        "systolic_bp":      (90, 180),
        "diastolic_bp":     (60, 110),
        "spo2":             (85.0, 100.0),
        "temperature":      (35.5, 40.5),
        "respiratory_rate": (10, 35),
        "blood_glucose":    (60, 400),
        "gcs_score":        (8, 15),
        "pain_level":       (0, 10),
    },
    "elderly": {
        "heart_rate":       (45, 120),
        "systolic_bp":      (100, 190),
        "diastolic_bp":     (65, 115),
        "spo2":             (82.0, 100.0),
        "temperature":      (35.0, 40.0),
        "respiratory_rate": (10, 30),
        "blood_glucose":    (60, 350),
        "gcs_score":        (8, 15),
        "pain_level":       (0, 10),
    },
}

# ── 증상 분류별 델타 보정 { condition: { vital_key: (min_delta, max_delta) } } ─
CONDITION_OVERRIDE: dict[str, dict[str, tuple]] = {
    "cardiac": {
        "heart_rate":   (-10, +30),   # 빠르거나 불규칙
        "systolic_bp":  (+10, +20),   # 고혈압 경향
        "spo2":         (-5.0, 0.0),  # 산소포화도 약간 저하
        "pain_level":   (+3, 0),      # 흉통 → 통증 높음
    },
    "respiratory": {
        "spo2":             (-8.0, 0.0),  # 산소포화도 저하
        "respiratory_rate": (+5, +10),    # 빈호흡
        "heart_rate":       (+5, +20),    # 보상성 빈맥
        "pain_level":       (+2, 0),
    },
    "trauma": {
        "heart_rate":       (+10, +30),  # 출혈성 빈맥
        "systolic_bp":      (-20, 0),    # 출혈 시 저혈압
        "gcs_score":        (-5, 0),     # 의식저하 가능
        "pain_level":       (+4, 0),     # 외상 → 고통증
        "respiratory_rate": (+3, +8),
    },
    "general": {},  # 보정 없음
}

# ── 위험 알림 임계값 ──────────────────────────────────────────────────────────
ALERT_THRESHOLDS: dict[str, dict] = {
    "heart_rate":       {"low": 40,   "high": 140},
    "systolic_bp":      {"low": 80,   "high": 185},
    "diastolic_bp":     {"low": 50,   "high": 120},
    "spo2":             {"low": 88.0, "high": None},
    "temperature":      {"low": 35.0, "high": 39.5},
    "respiratory_rate": {"low": 8,    "high": 30},
    "blood_glucose":    {"low": 70,   "high": 300},
    "gcs_score":        {"low": 9,    "high": None},
    "pain_level":       {"low": None, "high": 8},
}


def get_range(age_group: str, condition: str, vital_key: str) -> tuple:
    """나이대 + condition을 조합해 최종 (min, max) 범위를 반환합니다."""
    base_min, base_max = BASE_RANGES[age_group][vital_key]
    d_min, d_max = CONDITION_OVERRIDE.get(condition, {}).get(vital_key, (0, 0))

    final_min = max(base_min + d_min, 0)  # 음수 방지
    final_max = base_max + d_max

    if final_min > final_max:
        final_min = final_max

    return final_min, final_max

