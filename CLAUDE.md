# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

테스트용 JSON Dummy 데이터를 생성하는 도구. 사용자가 스키마(필드명, 타입, 제약조건 등)를 정의하면, 그에 맞는 JSON 데이터를 원하는 건수만큼 생성한다.

## 개발 환경

Python 3.14, 패키지 관리는 `uv` (pyproject.toml 기반).

```bash
# 가상환경 활성화 (Windows)
.venv\Scripts\activate

# 의존성 추가
uv add <package>

# 실행
python main.py

# 테스트 (pytest 설치 후)
pytest

# 단일 테스트 실행
pytest tests/test_<module>.py::test_<name> -v

# 린트
ruff check .
ruff format .
```

## 의도된 아키텍처

```
dummydatagenerator/
├── main.py              # CLI 진입점
├── schema/              # 스키마 정의 파싱 및 검증
│   └── parser.py
├── generators/          # 타입별 데이터 생성 로직
│   ├── base.py          # 공통 인터페이스
│   ├── primitives.py    # string, int, float, bool, date 등
│   └── composites.py    # nested object, array
├── output/              # 생성된 JSON 직렬화 및 파일 출력
└── tests/
```

### 핵심 흐름

1. 사용자가 JSON 스키마(또는 CLI 옵션)로 원하는 데이터 구조를 명세
2. `schema/parser.py`가 스키마를 내부 필드 정의 객체로 변환
3. `generators/`의 타입별 생성기가 각 필드에 맞는 랜덤 값을 생성
4. `output/`에서 지정 건수만큼 레코드를 조합해 JSON으로 반환

### 도메인 모델

**시료(Sample)** 가 데이터의 기본 단위이며, 다음 속성을 가진다.

| 필드 | 키 | 타입 | 설명 |
|------|----|------|------|
| 시료ID | `sample_id` | string (UUID) | 고유 식별자 |
| 이름 | `name` | string | 시료 이름 |
| 평균 생산시간 | `avg_production_time` | float (분) | 0 초과 |
| 수율 | `yield_rate` | float (%) | 0.0 ~ 100.0 |

생성 요청 예시:

```json
{
  "count": 10,
  "entity": "sample"
}
```

출력 예시:

```json
[
  {
    "sample_id": "a1b2c3d4-...",
    "name": "시료-001",
    "avg_production_time": 45.3,
    "yield_rate": 87.52
  }
]
```

## MCP 서버

`.mcp.json`에 GitHub MCP 서버가 설정되어 있다. GitHub 관련 작업(PR, 이슈 등)은 `mcp__github__*` 도구로 수행 가능.
`.mcp.json`는 GitHub에 업로드 하지 않음