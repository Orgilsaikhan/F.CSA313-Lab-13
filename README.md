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
- [x] Хэсэг B — Hypothesis (13 шинж чанар, 5 төрөл, Line/Branch 100%, алдааг ОЛСОН: `lab=41`, `(1,50,10,10,30) → 101`)
- [ ] Хэсэг C — 2 AI-гийн уралдаан: AI 1 (Claude Sonnet 5.5) ✅ алдааг ОЛСОН, mutmut 81 → 107/107 давталттай · AI 2 — хийгдэж байна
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

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

Файл: [`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py) — **13 шинж чанар, 5 өөр төрөл**. Профайл: `max_examples=500, deadline=None, derandomize=True` (үр дүн давтагдана).

| # | Шинж чанар | Функц | Төрөл | Үүсгэгч (муж) | Үр дүн |
|---|---|---|---|---|---|
| 1 | `test_letter_grade_in_valid_set` | letter_grade | гаралтын олонлог | float 0..100 | ✅ |
| 2 | `test_letter_grade_out_of_range_raises` | letter_grade | алдааны гэрээ | float < 0 ∪ > 100 | ✅ |
| 3 | `test_letter_grade_monotonic` | letter_grade | монотон | 2 × float 0..100 | ✅ |
| 4 | `test_gpa_within_0_4_and_between_min_max` | gpa | муж/инвариант | 1..20 оноотой жагсаалт | ✅ |
| 5 | `test_gpa_permutation_invariant` | gpa | метаморф | жагсаалт + `st.permutations` | ✅ |
| 6 | `test_gpa_duplication_invariant` | gpa | метаморф | жагсаалт × k (2..5) | ✅ |
| 7 | `test_gpa_error_contract` | gpa | алдааны гэрээ | `[]`; хүчинтэй + 1 буруу оноо | ✅ |
| 8 | `test_scholarship_in_valid_set_and_violation_zero` | scholarship | гаралтын олонлог + инвариант | gpa 0..4, кредит 0..40, bool | ✅ |
| 9 | `test_scholarship_monotonic_in_gpa_and_credits` | scholarship | монотон | 2 × gpa, 2 × кредит | ✅ |
| 10 | `test_scholarship_error_contract` | scholarship | алдааны гэрээ | gpa < 0 ∪ > 4, кредит -50..40 | ✅ |
| 11 | `test_total_score_contract_wide_domain` | total_score | алдааны гэрээ | **5 × int −5..60** (spec-ээс өргөн) | ❌ **олсон** → xfail |
| 12 | `test_total_score_always_0_100` | total_score | муж/инвариант (+ `target()`) | **5 × int −5..60** | ❌ **олсон** → xfail |
| 13 | `test_total_score_additive` | total_score | метаморф | мужид, нэг бүрэлдэхүүн +1 | ✅ |

Төрлүүд: **гаралтын олонлог** (1, 8), **алдааны гэрээ** (2, 7, 10, 11), **монотон** (3, 9), **муж/инвариант** (4, 8, 12), **метаморф** (5, 6, 13) — 4-өөс дээш шаардлагыг хангана.

**Өргөн муж:** `total_score`-ийн 5 параметрийг бүгдийг `st.integers(-5, 60)`-аас авсан — спецификацийн мужаас (0..10 / 0..40 / 0..30) хоёр тийш гадагш. Зөвхөн 0..40 мужид үүсгэсэн бол 41..50 хэзээ ч гарахгүй тул алдаа олдохгүй байсан.

### Олдсон сөрөг жишээнүүд (shrinking-ийн дараах ХАМГИЙН ЖИЖИГ)

`pytest tests_hypothesis -q --runxfail` (xfail тэмдэглэгээг түр үл тоож) — `results/hypothesis-red.txt`:

```
____________________ test_total_score_contract_wide_domain _____________________
>           with pytest.raises(ValueError):
E           Failed: DID NOT RAISE <class 'ValueError'>
E           Failing test case: test_total_score_contract_wide_domain(
E               att=0,
E               lab=41,
E               quiz1=0,
E               quiz2=0,
E               exam=0,
E           )
________________________ test_total_score_always_0_100 _________________________
>       assert 0 <= r <= 100
E       assert 101 <= 100
E       Failing test case: test_total_score_always_0_100(
E           att=1,
E           lab=50,
E           quiz1=10,
E           quiz2=10,
E           exam=30,
E       )
E       Highest target score: 106  (label='total_score')
2 failed, 11 passed in 7.94s
```

**Алдааны тайлбар.** Спецификаци: «лаб 0-40; гадуур бол ValueError», «буцаах утга ҮРГЭЛЖ 0-100». Код: `if lab < 0 or lab > 50:` — дээд заагийг **40-ийн оронд 50** гэж бичсэн (алдааны мессеж нь хүртэл «Лаб 0-40» гэдэг). Үр дагавар хоёр:

1. `lab ∈ (40, 50]` нь ValueError өгөх ёстой атал хүлээн авагдана. Shrinking бусад бүх оролтыг 0 руу, `lab`-ийг заагийн яг дараагийн утга **41** руу багасгасан — хамгийн жижиг сөрөг жишээ нь алдааны байрлалыг шууд заана.
2. Бусад бүрэлдэхүүн дээд заагтаа байхад нийлбэр **100-аас хэтэрнэ**: `1 + 50 + 10 + 10 + 30 = 101`. Shrinking `att`-ыг 1 хүртэл багасгасан: `att = 0` бол хамгийн их нь `0+50+10+10+30 = 100` — инвариант зөрчигдөхгүй; иймээс 101 бол хамгийн бага зөрчил. `target()` хайлтын явцад нийлбэрийг 106 хүртэл өсгөсөн (`Highest target score: 106`), дараа нь shrinking 101 болгож багасгасан.

**Ажиглалт — шинж чанар байхад хангалтгүй, үүсгэгч чухал.** Эхний хувилбарт (#12 `target()`-гүй) 500 санамсаргүй жишээнд 0..100 инвариант **унаагүй** (`results/hypothesis-v1-random.txt`: зөвхөн #11 унасан): нийлбэр 100-аас хэтрэхийн тулд 5 оролт **бүгд нэгэн зэрэг** дээд заагтаа ойр байх ёстой — −5..60 жигд үүсгэлтэд тийм магадлал маш бага. `hypothesis.target(r)` (targeted PBT) нь «их нийлбэр»-тэй жишээг илүүд үзэж хайлтыг тийш нь чиглүүлсний дараа нэг ажиллуулалтад олдсон.

Хоёр шинж чанарыг `@pytest.mark.xfail(strict=True, reason="НУУГДСАН АЛДАА …")` болгосон — багц ногоон (`11 passed, 2 xfailed` — `results/pytest-hypothesis.txt`), алдаа засагдмагц XPASS → strict тул **улаан** болж xfail-ийг арилгахыг сануулна.

| Хэмжүүр | Утга | Файл |
|---|---|---|
| `pytest tests_hypothesis -q` | 11 passed, 2 xfailed | `results/pytest-hypothesis.txt` |
| Line coverage | **39 / 39 = 100%** | `results/cov-hypothesis.txt` |
| Branch coverage | **30 / 30 = 100%** | `results/cov-hypothesis.txt` |
| Нуугдсан алдааг олсон уу? | **Тийм** — 2 шинж чанар, сөрөг жишээ `lab=41` ба `(1, 50, 10, 10, 30) → 101` | `results/hypothesis-red.txt` |

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

Хоёр AI-д **ижил prompt** (лабын жишээ prompt, монголоор) + `calc.py`-гийн бүтэн текст (docstring-спецификацитай нь) өгсөн. Prompt ба хариу бүрийг үг үсгээр нь `prompts/`-д хадгалсан; AI-гийн бичсэн файлыг **засваргүй** хуулж, дараа нь засвар бүрийг `# [Lab13 засвар]` тайлбартай хийсэн.

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

### AI 1 — Claude Sonnet 5.5 (Anthropic) → `tests_ai1/`

Шинэ, контекстгүй чат сесс; кодыг ажиллуулах, файл унших хэрэгсэлгүй (чат цонхонд буулгасантай ижил). Бүрэн яриа: [`prompts/ai1-claude.md`](prompts/ai1-claude.md).

**Хариу 1** → [`tests_ai1/test_calc_ai1.py`](tests_ai1/test_calc_ai1.py): 4 функц тус бүрд parametrize-тай зааг утга (59.99/60, 89.99/90, 3.79/3.8, 14/15 кредит …) ба алдааны замууд — нийт **97 тест**. Хариуныхаа төгсгөлд AI өөрөө: *«Bug found: `total_score` accepts lab up to 50 (code says `lab > 50`), but the spec and its own message say 0-40 … the return value can reach 110»* гэж бичсэн.

Анхны ажиллуулалт (`results/pytest-ai1-raw.txt`): **93 passed, 4 failed**.

#### Засварын бүртгэл (AI 1)

| # | Тест | Анхны үр дүн | Шалтгаан | Үйлдэл |
|---|---|---|---|---|
| 1 | `test_total_score_out_of_range_raises[args4]` — `(5, 40.01, 5, 5, 15)` | `DID NOT RAISE ValueError` | **Жинхэнэ алдаа** (true positive): spec-ээр лаб ≤ 40 | `xfail(strict=True)` — хасаагүй |
| 2 | `…[args5]` — `(5, 41, 5, 5, 15)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |
| 3 | `…[args6]` — `(5, 50, 5, 5, 15)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |
| 4 | `test_total_score_lab_over_40_never_exceeds_100` — `(10, 50, 10, 10, 30)` | `DID NOT RAISE` | true positive (нийлбэр 110) | `xfail(strict=True)` |

**Hallucination:** тестийн кодод **олдсонгүй** — үлдсэн 93 тестийн хүлээгдэж буй утга бүгд зөв (`8+30+7+6+20 = 71`, `gpa([90, 89.99]) = 3.5`, `scholarship(3.8, 11, False) = 50` …), ямар ч тест хасаагүй. Тайлбар хэсэгт нэг жижиг худал дүгнэлт бий: *«Fixes are very likely needed … in the docstring or messages»* — docstring ба мессеж аль хэдийн «0-40» гэж зөв бичигдсэн, буруу нь зөвхөн код (`> 50`).

#### Хэмжүүрээр давтах (AI 1)

Хариу 1-ийн хамралт аль хэдийн **Line 39/39, Branch 30/30 = 100%** (`results/cov-ai1-iter0.txt`) — «дутуу мөр» байхгүй. Тиймээс Лекц 13-ын мөчлөгийг (хэмжих → AI-д хэлэх → нэмэлт тест) дараагийн түвшний хэмжүүр болох **mutation score** (mutmut, Лаб 11-ийн PIT-тэй ижил санаа)-оор хийсэн: `scripts/mutmut_suite.sh tests_ai1` → 107 мутант, **81 алагдсан, 26 амьд** (`results/mutmut-ai1-iter0.txt`). 25 нь зөвхөн ValueError-ийн **мессежийг** өөрчилдөг (`None`, `"XX…XX"`, жижиг/том үсэг — AI-гийн тест `pytest.raises(ValueError)`-оор зөвхөн төрлийг шалгадаг), 1 нь `lab > 50 → lab > 51` (лаб=50 тест xfail тул алж чадаагүй, 51-ийг шалгасан тест байхгүй).

Амьд мутантуудын жагсаалтыг AI-д хэлж нэмэлт тест бичүүлсэн (prompt 2) → [`tests_ai1/test_calc_ai1_iter1.py`](tests_ai1/test_calc_ai1_iter1.py): 24 тест — мессежийг `str(e.value) == "..."`-аар яг тулгах, `lab ∈ {51, 51.5, 52, 100}`. **Анхнаасаа 24/24 ногоон, засвар шаардаагүй.**

| AI 1 | Тест | Line | Branch | mutmut (алагдсан) |
|---|---|---|---|---|
| Хариу 1 (засварын дараа) | 97 (93 + 4 xfail) | 100% | 100% | 81 / 107 (75.7%) |
| + Давталт 1 (mutmut-ийн амьд мутант) | 121 (117 + 4 xfail) | 100% | 100% | **107 / 107 (100%)** |

Файл: `results/pytest-ai1.txt`, `results/cov-ai1-iter1.txt`, `results/mutmut-ai1-iter1.txt`. AI өөрөө анхааруулсан: мессежийн текстийг спецификаци тодорхойлдоггүй тул эдгээр тест нь regression маягийн — мессежийг өөрчлөхөд унана.
