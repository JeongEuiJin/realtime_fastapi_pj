"""
simulator/runner.py
시뮬레이션 실행 흐름을 제어합니다.
- 환자 목록 로드
- 지정 간격으로 전체 환자 바이탈 사인 측정 및 출력 반복
"""
import time
from pathlib import Path

from simulator.utils.loader import load_patients
from simulator.helper.generator import generate_vitals
from simulator.helper.printer import print_vitals

DATA_PATH = Path(__file__).parent.parent / "data" / "patients.json"


def run_simulator(interval: float = 5.0, cycles: int = 3) -> None:
    """
    interval : 사이클 간격 (초, 기본값 5)
    cycles   : 반복 횟수 (0이면 무한 반복)
    """
    patients = load_patients(DATA_PATH)
    cycle_label = "무한" if cycles == 0 else str(cycles)
    print(f"\n✅  환자 {len(patients)}명 로드 완료. "
          f"{cycle_label}회 반복 / 간격 {interval}초\n"
          "   Ctrl+C 로 종료")

    cycle_count = 0
    try:
        while True:
            cycle_count += 1
            print(f"\n\n{'#'*60}")
            print(f"  🔄  사이클 #{cycle_count}  —  전체 환자 바이탈 측정")
            print(f"{'#'*60}")

            for patient in patients:
                vitals = generate_vitals(patient)
                print_vitals(patient, vitals)

            if cycles and cycle_count >= cycles:
                print("\n✅  지정 횟수 완료. 시뮬레이터 종료.")
                break

            print(f"\n⏳  {interval}초 후 다음 측정...")
            time.sleep(interval)

    except KeyboardInterrupt:
        print("\n\n⛔  시뮬레이터가 사용자에 의해 종료되었습니다.")

