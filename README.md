# Dummy Data Generator

테스트용 JSON 더미 데이터를 생성하는 CLI 도구.

## 개요

제조·실험 도메인의 테스트 데이터를 빠르게 만들기 위한 도구입니다.  
데이터의 기본 단위는 **시료(Sample)** 이며, 원하는 건수만큼 JSON으로 출력합니다.

## 요구사항

- Python 3.14 이상
- 외부 의존성 없음 (표준 라이브러리만 사용)

## 설치

```bash
git clone <repo-url>
cd dummydatagenerator
python -m venv .venv
.venv\Scripts\activate      # Windows
```

## 사용법

```bash
# 기본 10건 콘솔 출력
python main.py

# N건 콘솔 출력
python main.py 50

# N건을 파일로 저장 (UTF-8)
python main.py 100 samples.json
```

### 출력 예시

```json
[
  {
    "sample_id": "da9dbd88-c714-41fd-a106-78a18b20144f",
    "name": "시료-001",
    "avg_production_time": 65.7,
    "yield_rate": 25.77
  },
  {
    "sample_id": "0c350ca3-60fd-4cae-b04e-036362b845f0",
    "name": "시료-002",
    "avg_production_time": 44.9,
    "yield_rate": 12.86
  }
]
```

## 도메인 모델

### 시료 (Sample)

데이터의 기본 단위.

| 필드 | JSON 키 | 타입 | 범위 / 형식 |
|------|---------|------|------------|
| 시료ID | `sample_id` | string | UUID v4 |
| 이름 | `name` | string | `시료-001` 형식 (순번 3자리) |
| 평균 생산시간 | `avg_production_time` | float | 1.0 ~ 180.0 (분), 소수점 1자리 |
| 수율 | `yield_rate` | float | 0.0 ~ 100.0 (%), 소수점 2자리 |

## 프로젝트 구조

```
dummydatagenerator/
├── main.py                      # CLI 진입점
├── models/
│   └── sample.py                # Sample 데이터 클래스
└── generators/
    └── sample_generator.py      # 랜덤 Sample 생성 로직
```

| 모듈 | 역할 |
|------|------|
| `models/sample.py` | `Sample` dataclass 정의 및 `to_dict()` 직렬화 |
| `generators/sample_generator.py` | `generate_samples(count)` — UUID·랜덤값으로 Sample 리스트 생성 |
| `main.py` | 인자 파싱, JSON 직렬화, 콘솔·파일 출력 |
