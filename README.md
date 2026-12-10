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
- [x] Хэсэг A — Pynguin (26 тест, Line 100% / Branch 100%, алдааг ОЛООГҮЙ)
- [ ] Хэсэг B — Hypothesis
- [ ] Хэсэг C — 2 AI-гийн уралдаан
- [ ] Харьцуулалт ба дүгнэлт

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```
$ export PYNGUIN_DANGER_AWARE=1
$ pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 120
```

- Алгоритм: **DYNAMOSA** (анхдагч), fitness = branch coverage, assertion үүсгэлт = `MUTATION_ANALYSIS`, seed `1796864231005424911` — `pynguin-report/pynguin-config.txt`
- 120 секундын төсвөөс **~1 минутад** зогссон: зорилтот хамралт 100%-д хүрмэгц хайлт дуусдаг (`pynguin-report/statistics.csv` → `"calc","1.0"`). Лог дахь `Experienced timeout from test-case execution` анхааруулгууд нь санамсаргүй объектуудтай (lambda, set …) дуудлагын timeout — үр дүнд нөлөөгүй. — `results/pynguin-run.txt`
- Үүссэн файл: [`tests_pynguin/test_calc.py`](tests_pynguin/test_calc.py) — **26 тест** (`test_0` … `test_25`), засваргүй

| Хэмжүүр | Утга | Файл |
|---|---|---|
| `pytest tests_pynguin -q` | **24 passed, 2 xfailed** (бүгд ногоон) | `results/pytest-pynguin.txt` |
| Line coverage | **39 / 39 = 100%** | `results/cov-pynguin.txt` |
| Branch coverage | **30 / 30 = 100%** | `results/cov-pynguin.txt` |
| Нуугдсан алдааг олсон уу? | **Үгүй** | — |

### Үүссэн тестийн ажиглалт

**`test_1` — regression oracle, хачин оролт:**

```python
def test_1():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_70 = calc_.total_score(att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60)
    assert var_70 == pytest.approx(10.0, abs=0.01, rel=0.01)
```

Type hint байхгүй тул Pynguin `gpa`-д жагсаалтын оронд **bytes** өгсөн: `b"F"`-г давтахад `70` гэсэн бүхэл тоо гарна → `"C"` → голч `2.0`. Дараа нь тэр `2.0`-г `total_score`-ийн 5 параметрт бүгдэд нь өгч `10.0` гарсныг тэмдэглэсэн. Assertion нь «спецификаци юу гэж хэлдэг» биш, **«код одоо юу буцааж байна»**-г (`pytest.approx(..., abs=0.01)`) бичдэг — regression маягийн. Хүн ингэж бичихгүй: зорилго, нэр (`var_60`), спецификацийн холбоос алга.

**`test_15` — заагаас хол утгаар салбар хамарсан:**

```python
def test_15():
    var_60 = calc_.gpa(scores=b"F")
    ...
    with pytest.raises(ValueError):
        calc_.total_score(att=var_60, lab=972.8, quiz1=-541.1, quiz2=var_60,
                          exam=lambda *args, **kwargs: True)
```

`lab > 50` салбарын True талыг **`lab=972.8`**-аар хамарсан (False талыг `lab=2.0` нь `test_1`-д). Branch coverage-ийн хувьд энэ салбар «бүрэн» — гэвч алдаатай муж болох **41..50**-ыг хэзээ ч оролдоогүй. `exam`-д lambda өгсөн ч `lab` шалгалт эхэлж ажиллаад ValueError шидэх тул lambda огт хүрэгдэхгүй.

**`test_22` — xfail(strict=True), «хүлээгдээгүй» exception:**

```python
@pytest.mark.xfail(strict=True)
def test_22():
    var_86 = calc_.scholarship(gpa_val=3.8, credits=1838, has_violation={})
    assert var_86 == 100
    calc_.letter_grade(score=lambda *args, **kwargs: "A")
```

`letter_grade(lambda)` → `TypeError` (`<` харьцуулалт lambda-д ажиллахгүй). Pynguin энэ exception зөв эсэхийг мэдэхгүй тул тестийг **xfail** болгож «одоогийн зан төлөв»-өөр тэмдэглэсэн. Мөн `has_violation={}` (хоосон dict = falsy) гэх мэт төрлийн хольц, `test_11`-д модулийн **docstring-ийг бүхэлд нь dict-ийн түлхүүр** болгосон (constant seeding модулийн тогтмол мөрүүдийг ашигладаг) зэрэг нь хүний бичсэн тестэд тохиолдохгүй.

**Хүний тестээс ялгаа:** (1) утгагүй нэр (`test_0`, `var_60`); (2) assertion = одоогийн гаралт, спецификаци биш; (3) зааг утга (89.99/90, 40/41) биш, хайлтын явцад тааралдсан дурын утга (972.8, -3310.57); (4) санамсаргүй төрлүүд (bytes, set, lambda, dict); (5) давхардал — `test_0` нь `test_1`-ийн эхний хэсэг, `test_4`/`test_7`/`test_10` ижил угтвартай. Давуу тал: 1 минутад, гар хүчгүйгээр 100% хамралттай regression багц.

### Асуулт: Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 26 тест бүгд алдаатай код дээр ногоон. Pynguin-ий oracle нь **одоогийн зан төлөв**: тэр `total_score(10, 45, 10, 10, 30)`-г үүсгэсэн ч `assert var == 105` гэж алдааг «зөв» болгон бэхэлнэ — спецификацигүй тул «буруу» гэж хэлэх эх сурвалж байхгүй. Нэмээд fitness нь branch coverage: `lab > 50` салбарыг 972.8 ба 2.0 хоёр хамарсан мөчид хайлтад 41..50 руу явах дарамт үлдэхгүй — **100% branch coverage ≠ алдаагүй**.
