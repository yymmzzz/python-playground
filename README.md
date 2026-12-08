# python-playground

[Python 오픈북](https://python-openbook.vercel.app/)을 토대로 파이썬을 실습하는 개인 공부 공간입니다.
새싹 Enterprise AI Cloud MSP 과정의 Python 운영자동화 모듈 대비용입니다.

## 환경

- Windows 11 / Python 3.15
- VS Code + 확장: Python, Pylance, Ruff
- 가상환경: `.venv`

## 시작하기

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 폴더 구조

```
python-playground/
├─ .vscode/settings.json   # 포매터(Ruff)·타입체크 설정
├─ ch01/                   # 장별 실습 코드 (오픈북 목차와 동일)
├─ ch02/
├─ ...
├─ projects/               # 미니 프로젝트 P1~P3
├─ requirements.txt
└─ README.md
```

## 진도

- [ ] Part 1 — VS Code 환경 설정 (01~02)
- [ ] Part 2 — JS 개발자를 위한 핵심 문법 (03~15)
- [ ] Part 3 — 클라우드 운영자동화 (16~21)
- [ ] Part 4 — 데이터·AI 과정 대비 (22~24)
- [ ] 미니 프로젝트 P1 · P2 · P3

## 규칙

- 코드 주석과 설명은 한국어로 작성
- "에이전트 없이" 미션과 연습문제는 AI 도움 없이 직접 풀기 (막히면 오픈북 해당 장을 다시 읽기)
- 한 장을 끝낼 때마다 커밋 (예: `ch07: 반복문 연습문제 풀이`)
- AWS 키·비밀번호는 `.env`에만 두고 절대 커밋하지 않기
