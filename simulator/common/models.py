"""
common/models.py
프로젝트 전역에서 공유되는 핵심 데이터 모델을 정의합니다.
- Patient  : 환자 기본 정보
- VitalSigns : 측정된 바이탈 사인 수치
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Patient:
    """응급실 환자 기본 정보"""
    patient_id: str
    name: str
    age: int
    gender: str       # "male" | "female"
    condition: str    # "cardiac" | "respiratory" | "trauma" | "general"
    notes: Optional[str] = ""

    @property
    def age_group(self) -> str:
        """나이대 분류: child(≤12) / adult(13-64) / elderly(≥65)"""
        if self.age <= 12:
            return "child"
        elif self.age <= 64:
            return "adult"
        else:
            return "elderly"


@dataclass
class VitalSigns:
    """환자 바이탈 사인 측정값"""
    heart_rate: int        # bpm
    systolic_bp: int       # mmHg  (수축기 혈압)
    diastolic_bp: int      # mmHg  (이완기 혈압)
    spo2: float            # %     (산소포화도)
    temperature: float     # °C    (체온)
    respiratory_rate: int  # 회/분 (호흡수)
    blood_glucose: int     # mg/dL (혈당)
    gcs_score: int         # 3–15  (의식수준)
    pain_level: int        # 0–10  (통증지수)

    def to_dict(self) -> dict:
        return {
            "heart_rate":       self.heart_rate,
            "systolic_bp":      self.systolic_bp,
            "diastolic_bp":     self.diastolic_bp,
            "spo2":             self.spo2,
            "temperature":      self.temperature,
            "respiratory_rate": self.respiratory_rate,
            "blood_glucose":    self.blood_glucose,
            "gcs_score":        self.gcs_score,
            "pain_level":       self.pain_level,
        }

