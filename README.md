# OrderLab - Python CI/CD

대학교 오픈소스SW개발 실습, Python_CICD.pdf 기준. 현재 Level 4까지 구현.
Python 3.14, Ruff lint/format, pytest, CSV 매출 집계, FastAPI app factory, GitHub Actions/Pages.

## 실행 (프로젝트 루트)
```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m ruff format --check .
.venv\Scripts\python -m pytest --cov=orderlab --cov-report=xml --cov-report=term-missing
python generate_report.py
```
Linux/macOS는 `.venv/bin/python` 사용. API는 `create_app()`을 TestClient로 테스트한다.
가격/수량 음수 거부, 할인율0~100, 할인 후50000원 이상 무료배송(0원도 배송비 없음).
CSV 샘플 매출은35000원. Pages에는 정적 HTML만 배포한다.

## 단계 및 검증
- L1 (PDF14~19): subtotal, 정상/0/음수, Ruff/pytest 실패 후 복구.
- L2 (20~25): 할인·배송, 49999/50000/50001, 예외/parametrize.
- L3 (26~31): CSV, tmp_path/fixture, coverage artifact.
- L4 (32~39): POST201, GET200/404, 입력422, app별 상태 격리, Ubuntu/Windows matrix.
- L5 (40~46,49~50): PR에서는 배포 제외, main push에서는 lint/test → quality → deploy.

PDF 예제 함수·클래스·경로 유지. 보고서 함수만 main guard로 감싸 회귀테스트 가능하게 구성.
PDF L4 matrix를 최종에도 유지하며 quality가 lint와 두 OS 테스트 성공에 의존한다.
의존성은 실제 Python3.14 설치 결과로 고정했다. 원본 강의자료는 재배포하지 않는다.
실제 원격 실행과 PR/배포 근거는 완료 후 VALIDATION.md에 기록한다.
