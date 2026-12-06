# 실제 검증 결과

검증일: 2026-12-07 (Asia/Seoul). 가상 실행 결과 없이 로컬 Python3.14.10과 GitHub Actions로 확인.

| Level | 로컬 결과 | 실제 GitHub Actions |
|---|---|---|
| 1 | Ruff lint/format PASS, pytest3 PASS. 미사용 import F401 및 틀린 기댓값으로1 FAIL 후 복구 | [성공](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47712942679) |
| 2 | 16 PASS. 49999/50000/50001, -1/101, 0·100%할인 | [성공](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713011335) |
| 3 | 21 PASS. CSV fixture/tmp_path/빈파일/숫자오류/없는파일, coverage.xml | [성공·artifact](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713014630) |
| 4 | 28 PASS, 모든 orderlab 코드100%. 201/200/404/422와 상태 격리 | [Ubuntu/Windows·lint 성공](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713073454) |
| 5 | 보고서 생성/회귀테스트 포함29 PASS, 최종 PR 추가 후30 PASS | [첫 품질 검사·Pages 배포 성공](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713076032) |

## 최종 PR 실패 → 수정 → 병합
- [본인 저장소 PR #1](https://github.com/yszim725324-arch/orderlab-project/pull/1): 할인 후 정확히50000원 회귀테스트 추가.
- 배송 조건 `<`를 의도적으로`<=`로 바꿔50000원에 배송비3000원이 붙는 버그 재현.
- [PR 실패](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713143317): lint PASS, 양쪽OS 테스트 FAIL, quality/deploy SKIPPED.
- `<`로 복구한 뒤 테스트는 유지. 로컬30 PASS, orderlab100%.
- [수정 PR 성공](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713293692): Ubuntu/Windows·lint·quality PASS, deploy SKIPPED.
- 최종 diff는 회귀테스트4줄 추가만 남는 것을 검토한 뒤 merge commit683c8f3으로 병합.

## main 배포 차단 실험
- [실제 main 실패 실행](https://github.com/yszim725324-arch/orderlab-project/actions/runs/47713490425).
- lint PASS, 양쪽OS 테스트 FAIL, quality/deploy SKIPPED 확인.
- 올바른 조건으로 복구하고 같은30개 테스트 재검증. 최종 성공 실행은 Actions 최신 main에서 확인.
- 이전 성공 배포는 보존되었으며 실패한 코드는 배포되지 않았다.

## 공개 결과
- [Pages](https://yszim725324-arch.github.io/orderlab-project/): HTTP200, OrderLab Report, Revenue:35,000 KRW 확인.
- 두 OS 각각 coverage artifact가 생성되며 이름 충돌 없이 저장됨.
- `requirements-dev.txt`는 실제 설치된 의존성 버전으로 고정.
- 현재 Starlette는 수업 지정 httpx 사용에 deprecation warning1개를 표시하나30개 테스트는 통과한다. 경고나 테스트를 숨기지 않았다.

## PDF와의 작은 차이
- L4의OS matrix를 최종에도 유지. lint/test → quality → deploy로 성공 의존성 연결.
- generate_report를 함수/main guard로 감싸 보고서 회귀테스트 추가.
- 최종 워크플로는 중복 실행 방지를 위해 `.github/workflows/ci.yml` 한 파일에 통합.
- 선택 Conda 실습은 venv 선택에 따라 제외.
