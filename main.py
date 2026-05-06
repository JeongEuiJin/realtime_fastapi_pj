"""
main.py — CLI 진입점
실행: python main.py [--interval 초] [--cycles 횟수]
실행 로직은 simulator.runner 에서 담당합니다.
"""
import argparse
from simulator.runner import run_simulator


def main() -> None:
    parser = argparse.ArgumentParser(description="응급실 환자 바이탈 사인 시뮬레이터")
    parser.add_argument("--interval", type=float, default=5.0,
                        help="측정 사이클 간격 (초, 기본값: 5)")
    parser.add_argument("--cycles",   type=int,   default=3,
                        help="반복 횟수 (0=무한, 기본값: 3)")
    args = parser.parse_args()
    run_simulator(interval=args.interval, cycles=args.cycles)


if __name__ == "__main__":
    main()

