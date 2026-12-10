# Lab 13 - B222270044 - Г. Оргилсайхан

**Сэдэв:** Автомат тест үүсгэлт — Pynguin (хайлт), Hypothesis (шинж чанар), LLM (2 AI) аргуудыг `calc.py` дээр уралдуулах (F.CSA313, 2026)

```
$ python3 --version
Python 3.12.16

$ python3 -c "import calc; print(calc.letter_grade(95))"
A

$ pip list (гол багцууд)
coverage          7.18.0
hypothesis        6.170.36
mutmut            3.10.0
pynguin           0.48.0
pytest            8.4.2
pytest-cov        7.1.0
```

Орчин: Ubuntu 26.04.1 LTS · Python 3.12.16 (`venv/`) · pytest 8.4.2 + pytest-cov 7.1.0 · Pynguin 0.48.0 · Hypothesis 6.170.36 · mutmut 3.10.0 — `results/env.txt`

Starter commit: `86dec0c` — `calc.py`-г **өөрчлөхгүй** (бай модуль; нуугдсан алдааг засах нь энэ лабын даалгавар биш, аль арга олохыг л хэмжинэ).

### Орчны тэмдэглэл

- Системийн Python 3.14 тул venv-ийг **Python 3.12**-оор үүсгэсэн (`python3.12 -m venv venv`) — Pynguin нь шинэ Python хувилбарыг дэмжихгүй байх эрсдэлтэй.
- `pytest tests_pynguin -q` анх `ModuleNotFoundError: No module named 'calc'` өгсөн: pytest-ийн `prepend` импорт горим зөвхөн тестийн хавтсыг (`tests_pynguin/`) `sys.path`-д нэмдэг. Root-д `pytest.ini` (`pythonpath = .`) нэмж бүх `tests_*/` хавтаснаас `import calc` ажилладаг болгосон.

## Явц

- [x] Алхам 1 — орчин (venv, requirements, `pytest.ini`, `.gitignore`)
- [ ] Хэсэг A — Pynguin
- [ ] Хэсэг B — Hypothesis
- [ ] Хэсэг C — 2 AI-гийн уралдаан
- [ ] Харьцуулалт ба дүгнэлт
