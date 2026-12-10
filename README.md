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

## Товч үр дүн

| Арга | Тест | Line % | Branch % | mutmut (алагдсан) | Нуугдсан алдааг олсон уу? |
|---|---|---|---|---|---|
| Pynguin (хайлт) | 26 | 100 | 100 | 50 / 107 | **Үгүй** — regression oracle |
| Hypothesis (шинж чанар) | 13 шинж чанар | 100 | 100 | 50 / 107 | **Тийм** — `lab=41`; `(1,50,10,10,30) → 101` |
| AI 1 — Claude Sonnet 5.5 | 97 → 121 | 100 | 100 | 81 → 107 / 107 | **Тийм** — 4 тест + тайлбартаа |
| AI 2 — Claude Haiku 5.5 | 67 → 88 | 100 | 100 | 81 → 107 / 107 | **Тийм** — 2 тест + тайлбартаа |

**Нуугдсан алдаа:** `total_score`-д `if lab < 0 or lab > 50:` — спецификаци «лаб 0-40» тул лаб 41..50 хүлээн авагдаж, нийт оноо 100-аас хэтэрнэ (хамгийн ихдээ 110). `calc.py`-г өөрчлөөгүй; алдааг илрүүлсэн 13 тестийг `xfail(strict=True)` болгосон. Бүх багц хамтдаа: **454 passed, 13 xfailed** (`results/pytest-all.txt`).

## Явц

- [x] Алхам 1 — орчин (venv, requirements, `pytest.ini`, `.gitignore`)
- [x] Хэсэг A — Pynguin (26 тест, Line 100% / Branch 100%, алдааг ОЛООГҮЙ)
- [x] Хэсэг B — Hypothesis (13 шинж чанар, 5 төрөл, Line/Branch 100%, алдааг ОЛСОН: `lab=41`, `(1,50,10,10,30) → 101`)
- [x] Хэсэг C — 2 AI-гийн уралдаан: AI 1 (Claude Sonnet 5.5) ба AI 2 (Claude Haiku 5.5) хоёулаа алдааг ОЛСОН, mutmut-аар давтаж 81 → 107/107; код+spec өгөхөд hallucination 0, **зөвхөн spec өгөхөд AI 2 — 9 тест hallucination** (`gpa`-д үсэг)
- [x] Харьцуулалт ба дүгнэлт
- [x] Нэмэлт даалгавар — Сонголт 1: mutmut-аар 4 багцын mutation score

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

**Hallucination:** тестийн кодод **олдсонгүй** — үлдсэн 93 тестийн хүлээгдэж буй утга бүгд зөв (`8+30+7+6+20 = 71`, `gpa([90, 89.99]) = 3.5`, `scholarship(3.8, 11, False) = 50` …), ямар ч тест хасаагүй (hallucination-ы жишээ доорх [зөвхөн спецификаци өгсөн туршилт](#нэмэлт-туршилт-зөвхөн-спецификаци-black-box--hallucination-ы-жишээ)-д гарсан). Тайлбар хэсэгт нэг жижиг худал дүгнэлт бий: *«Fixes are very likely needed … in the docstring or messages»* — docstring ба мессеж аль хэдийн «0-40» гэж зөв бичигдсэн, буруу нь зөвхөн код (`> 50`).

#### Хэмжүүрээр давтах (AI 1)

Хариу 1-ийн хамралт аль хэдийн **Line 39/39, Branch 30/30 = 100%** (`results/cov-ai1-iter0.txt`) — «дутуу мөр» байхгүй. Тиймээс Лекц 13-ын мөчлөгийг (хэмжих → AI-д хэлэх → нэмэлт тест) дараагийн түвшний хэмжүүр болох **mutation score** (mutmut, Лаб 11-ийн PIT-тэй ижил санаа)-оор хийсэн: `scripts/mutmut_suite.sh tests_ai1` → 107 мутант, **81 алагдсан, 26 амьд** (`results/mutmut-ai1-iter0.txt`). 25 нь зөвхөн ValueError-ийн **мессежийг** өөрчилдөг (`None`, `"XX…XX"`, жижиг/том үсэг — AI-гийн тест `pytest.raises(ValueError)`-оор зөвхөн төрлийг шалгадаг), 1 нь `lab > 50 → lab > 51` (лаб=50 тест xfail тул алж чадаагүй, 51-ийг шалгасан тест байхгүй).

Амьд мутантуудын жагсаалтыг AI-д хэлж нэмэлт тест бичүүлсэн (prompt 2) → [`tests_ai1/test_calc_ai1_iter1.py`](tests_ai1/test_calc_ai1_iter1.py): 24 тест — мессежийг `str(e.value) == "..."`-аар яг тулгах, `lab ∈ {51, 51.5, 52, 100}`. **Анхнаасаа 24/24 ногоон, засвар шаардаагүй.**

| AI 1 | Тест | Line | Branch | mutmut (алагдсан) |
|---|---|---|---|---|
| Хариу 1 (засварын дараа) | 97 (93 + 4 xfail) | 100% | 100% | 81 / 107 (75.7%) |
| + Давталт 1 (mutmut-ийн амьд мутант) | 121 (117 + 4 xfail) | 100% | 100% | **107 / 107 (100%)** |

Файл: `results/pytest-ai1.txt`, `results/cov-ai1-iter1.txt`, `results/mutmut-ai1-iter1.txt`. AI өөрөө анхааруулсан: мессежийн текстийг спецификаци тодорхойлдоггүй тул эдгээр тест нь regression маягийн — мессежийг өөрчлөхөд унана.

### AI 2 — Claude Haiku 5.5 (Anthropic) → `tests_ai2/`

AI 1-тэй **яг ижил нөхцөл**: шинэ, контекстгүй, хэрэгсэлгүй чат сесс, ижил prompt + `calc.py`. Бүрэн яриа: [`prompts/ai2-claude-haiku.md`](prompts/ai2-claude-haiku.md).

> **Хязгаарлалт:** хоёр AI хоёулаа Anthropic-ийн загвар — энэ харьцуулалт «өөр компани» биш, **том (Sonnet) ба жижиг/хурдан (Haiku) загвар**-ын ялгааг харуулна.

**Хариу 1** → [`tests_ai2/test_calc_ai2.py`](tests_ai2/test_calc_ai2.py): **67 тест** — зааг утга (99.99, 59.99/60 …), `gpa`-гийн бутархай голч (`[70, 69.99, 70] → 5/3`), `scholarship`-ийн шалгалтын дараалал (`scholarship(5.0, 10, True)` → зөрчлөөс өмнө ValueError). AI тайлбартаа: *«The spec says lab is 0-40, but `total_score` checks `lab > 50` … the maximum sum becomes 110»* гэж алдааг нэрлэж, бас *«Plain `pytest` from the project root may fail with `ModuleNotFoundError: calc`»* гэж Хэсэг A-д бидэнд тохиолдсон асуудлыг урьдчилан хэлсэн.

Анхны ажиллуулалт (`results/pytest-ai2-raw.txt`): **65 passed, 2 failed**.

#### Засварын бүртгэл (AI 2)

| # | Тест | Анхны үр дүн | Шалтгаан | Үйлдэл |
|---|---|---|---|---|
| 1 | `test_total_score_out_of_range_raises[args3]` — `(0, 41, 0, 0, 0)` | `DID NOT RAISE ValueError` | **Жинхэнэ алдаа** (true positive) | `xfail(strict=True)` — хасаагүй |
| 2 | `…[args4]` — `(0, 50, 0, 0, 0)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |

**Hallucination (үндсэн туршилт):** тестийн кодод **олдсонгүй** — 65 тестийн хүлээгдэж буй утга бүгд зөв, тайлбарын 5 цэг бүгд үнэн (зөвхөн spec өгөхөд Haiku 9 тест hallucination хийсэн — доор). Харин нэг **сул/хуурамч баталгаатай тест** бий:

```python
@pytest.mark.parametrize("args", [(10, 40, 10, 10, 30), (10, 40, 10, 10, 0), (0, 0, 0, 0, 30)])
def test_total_score_stays_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100
```

Нэр нь «0..100 инвариант»-ыг шалгана гэж амлавч зөвхөн **хүчинтэй** оролт ашигласан тул алдаатай код дээр ч хэзээ ч унахгүй — инвариант эвдэрдэг муж (лаб 41..50) огт орохгүй. Hypothesis-ийн #12 шинж чанар яг энэ инвариантыг өргөн мужид шалгаж 101-ийг олсон (Хэсэг B).

#### Хэмжүүрээр давтах (AI 2)

Хамралт мөн **100% / 100%** (`results/cov-ai2-iter0.txt`) тул AI 1-тэй ижил аргаар mutmut ашигласан: **81/107**, амьд 26 мутант AI 1-ийнхтэй **яг ижил** (25 мессеж + `lab > 51`) — `results/mutmut-ai2-iter0.txt`. Жагсаалтыг AI-д өгч (prompt 2) → [`tests_ai2/test_calc_ai2_iter1.py`](tests_ai2/test_calc_ai2_iter1.py): 21 тест, **анхнаасаа 21/21 ногоон**. AI өөрөө *«The Cyrillic strings were typed in by hand, so compare them byte-for-byte»* гэж анхааруулсан — шалгахад бүгд яг таарсан.

| AI 2 | Тест | Line | Branch | mutmut (алагдсан) |
|---|---|---|---|---|
| Хариу 1 (засварын дараа) | 67 (65 + 2 xfail) | 100% | 100% | 81 / 107 (75.7%) |
| + Давталт 1 (mutmut-ийн амьд мутант) | 88 (86 + 2 xfail) | 100% | 100% | **107 / 107 (100%)** |

Файл: `results/pytest-ai2.txt`, `results/cov-ai2-iter1.txt`, `results/mutmut-ai2-iter1.txt`.

### AI 1 ба AI 2-ын харьцуулалт

| | AI 1 — Claude Sonnet 5.5 | AI 2 — Claude Haiku 5.5 |
|---|---|---|
| Хариу 1-ийн тест | 97 | 67 |
| Анхны ажиллуулалт | 93 passed, 4 failed | 65 passed, 2 failed |
| Унасан тестийн шалтгаан | 4 бүгд жинхэнэ алдаа | 2 бүгд жинхэнэ алдаа |
| Hallucination — тестийн код (код + spec) | 0 | 0 |
| Hallucination — тестийн код (**зөвхөн spec**, доор) | 0 | **9 тест** — `gpa`-д үсэг (`["A"]`) өгсөн |
| Hallucination — тайлбар | 1 жижиг («docstring/мессежийг засах») | 0 |
| Сул тест | — | `test_total_score_stays_within_0_100` (хүчинтэй оролт л) |
| Лаб-ын заагийг шалгасан утга | 40.01, 41, 50 + `(10,50,10,10,30)` → 110 | 41, 50 |
| Line / Branch | 100% / 100% | 100% / 100% |
| mutmut: хариу 1 → давталт 1 | 81 → **107** / 107 (+24 тест) | 81 → **107** / 107 (+21 тест) |
| Нуугдсан алдааг олсон уу? | **Тийм** | **Тийм** |

Том загвар илүү олон, илүү нарийн зааг (40.01 — бутархай, «110 болно» гэсэн үр дагавар) бичсэн; жижиг загвар цөөн тестээр **ижил хамралт, ижил mutation score**-т хүрсэн ч нэг «хоосон» тест оруулсан.

### Нэмэлт туршилт: зөвхөн спецификаци (black-box) — hallucination-ы жишээ

Үндсэн туршилтад (код + спецификаци) хоёр AI-гийн тестийн кодод hallucination гараагүй. Иймд AI-д **хэрэгжүүлэлтийг харуулахгүй**, зөвхөн docstring-спецификаци + функцийн толгойг (`def gpa(scores): ...`) өгч ижил prompt-оор дахин бичүүлсэн — TDD-д код бичигдэхээс өмнө тест бичдэгтэй ижил нөхцөл. Спецификацид бичигдээгүй зүйлийг (параметрийн төрөл г.м.) AI таах шаардлагатай болдог. Бүрэн яриа: [`prompts/blackbox-spec-only.md`](prompts/blackbox-spec-only.md) → [`tests_blackbox/`](tests_blackbox/).

Анхны ажиллуулалт (`results/pytest-blackbox-raw.txt`): **207 passed, 12 failed** — AI 1: 119 тестээс 2 унасан, AI 2: 100 тестээс 10 унасан.

#### Засварын бүртгэл (black-box)

| # | AI | Тест | Анхны үр дүн | Ангилал | Үйлдэл |
|---|---|---|---|---|---|
| 1–9 | AI 2 (Haiku) | `test_gpa_average[grades0..8]` — `calc.gpa(["A"])`, `calc.gpa(["A", "B", "B"])` … | `TypeError: '<' not supported between instances of 'str' and 'int'` | **HALLUCINATION** — API-г зохиосон | **ЗАССАН**: үсэг бүрийг мужийн төлөөлөх оноо руу (`A→95, B→85, C→75, D→65, F→30`) хөрвүүлж, хүлээгдэх утгыг хэвээр үлдээсэн |
| 10 | AI 2 (Haiku) | `test_total_score_out_of_range_raises[args3]` — `(0, 41, 0, 0, 0)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |
| 11 | AI 1 (Sonnet) | `test_total_score_component_out_of_range_raises[args4]` — `(0, 40.01, 0, 0, 0)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |
| 12 | AI 1 (Sonnet) | `…[args5]` — `(0, 41, 0, 0, 0)` | `DID NOT RAISE` | true positive | `xfail(strict=True)` |

**Hallucination #1 — оршин байхгүй API (AI 2):**

```python
@pytest.mark.parametrize("grades, expected", [(["A"], 4.0), (["B"], 3.0), ..., (["A", "B", "B"], pytest.approx(10 / 3))])
def test_gpa_average(grades, expected):
    assert calc.gpa(grades) == expected        # бодит gpa() нь тоон оноо авна → TypeError
```

Спецификаци `gpa(scores): дүнгүүдийн голч (A=4, B=3, …)` гэдэг — параметрийн нэр нь **`scores`** (оноо) ба модулийн бусад функц (`letter_grade(score)`) оноог үсэг рүү хөрвүүлдэг. Haiku «A=4» гэсэн хэсгийг уншаад функцийг үсэг авдаг гэж **итгэлтэйгээр зохиосон** (тэмдэглэлдээ *«`gpa` is assumed to take letter grades»* гэж таамаглалаа бичсэн ч 9 тестийг бүгд түүн дээр барьсан). Ижил спецификацийг авсан Sonnet зөв таасан (*«I assumed `gpa()` takes numeric scores … The spec doesn't say so outright»*). Тестийн санаа (голчийн тооцоо) зөв тул хасаагүй, оролтыг нь засав.

**Hallucination #2 — «хуурамч баталгаа» (хоёр AI):** хоёулаа «0..100 үргэлж» инвариантыг зөвхөн **хүчинтэй** оролтоор шалгасан тул алдаатай код дээр ч хэзээ ч унахгүй. Haiku бүр *«`total_score` is checked over all 32 min/max boundary combinations, including the 0-100 range guarantee, so it is the most likely place for the planted bug to show up»* гэж тайлбарласан — 32 хослол бүгд лаб ∈ {0, 40} тул алдаатай муж (41..50) нэг ч удаа орохгүй; тест нь амласнаа шалгадаггүй. Код засах шаардлагагүй (ногоон), гэхдээ нэр/тайлбар нь худал баталгаа өгдөг.

Засварын дараа: **216 passed, 3 xfailed** (`results/pytest-blackbox.txt`), Line/Branch 100% / 100% (`results/cov-blackbox.txt`). Зөвхөн спецификацитай байхад ч хоёр AI нуугдсан алдааг **олсон** (лаб 40.01/41) — учир нь oracle нь спецификаци, код биш.

### Асуулт: аль нэг AI нуугдсан алдааг олсон уу?

**Хоёулаа олсон** — тест ажиллуулахаас ӨМНӨ, хариуныхаа тайлбарт алдааг нэрлэсэн. LLM тестийн oracle-ыг кодоос биш **спецификациас** авдаг учраас: docstring-д «лаб 0-40», «буцаах утга ҮРГЭЛЖ 0-100» гэж байхад код `lab > 50` гэдэг нь code review шиг уншихад шууд зөрчил болж харагдана. Спецификаци өгөөгүй бол AI-д «зөв»-ийн цорын ганц эх сурвалж нь код өөрөө — тэр `lab > 50`-г үнэн гэж үзэж `total_score(0, 50, 0, 0, 0) == 50` гэх мэт тест бичих буюу Pynguin шиг одоогийн зан төлөвийг бэхлэх байсан. (Тайлбар: `calc.py`-д «ЗОРИУДААР суулгасан алдаа бий» гэсэн сануулга ба `"Лаб 0-40 хооронд"` мессеж хоёулаа AI-д нэмэлт сэжүүр болсон — мессеж нь өөрөө жижиг спецификаци.)

## Харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 100 (39/39) | 100 (30/30) | **Үгүй** — 26 тест бүгд алдаатай код дээр ногоон; `lab > 50` салбарыг `lab=972.8`-аар хамарсан, assertion = одоогийн гаралт |
| Hypothesis | 100 (39/39) | 100 (30/30) | **Тийм** — өргөн мужийн гэрээ: `lab=41` → ValueError гараагүй; 0..100 инвариант (`target()`-тэй): `(1, 50, 10, 10, 30) → 101` |
| AI 1 — Claude Sonnet 5.5 | 100 (39/39) | 100 (30/30) | **Тийм** — `lab ∈ {40.01, 41, 50}` + `(10,50,10,10,30)` гэсэн 4 тест унасан, тайлбартаа алдааг нэрлэсэн |
| AI 2 — Claude Haiku 5.5 | 100 (39/39) | 100 (30/30) | **Тийм** — `lab ∈ {41, 50}` гэсэн 2 тест унасан, тайлбартаа алдааг нэрлэсэн |

| Нэмэлт үзүүлэлт | Pynguin | Hypothesis | AI 1 | AI 2 |
|---|---|---|---|---|
| Хүний оролцоо | 1 команд | шинж чанар бүрийг бичих | prompt 2 + засвар | prompt 2 + засвар |
| Үүсгэх хугацаа | ~1 мин (120 с төсөв) | гараар | нэг хариу | нэг хариу |
| Oracle-ын эх сурвалж | одоогийн зан төлөв | спецификаци (ерөнхий хууль) | спецификаци (тодорхой утга) | спецификаци (тодорхой утга) |
| Уншигдах байдал | муу (`var_60`, bytes, lambda) | дунд (шинж чанар = спецификаци) | сайн (parametrize, тайлбар) | сайн |
| Засвар / hallucination | — | — | 4 xfail, кодод 0; black-box: 2 xfail, 0 | 2 xfail, 1 сул тест; black-box: **9 hallucination (зассан)** + 1 xfail |
| mutmut | 50 / 107 (46.7%) | 50 / 107 (46.7%) | 81 → 107 / 107 | 81 → 107 / 107 |

## Нэмэлт даалгавар — Сонголт 1: Mutation шүүлтүүр (mutmut)

mutmut 3.10 нь `--paths-to-mutate` тугийг хассан, тохиргоог `setup.cfg`-ээс уншдаг тул багц бүрийг тусад нь хэмжих [`scripts/mutmut_suite.sh`](scripts/mutmut_suite.sh) бичсэн (түр `setup.cfg`: `source_paths = calc.py`, тест сонголт = тухайн хавтас; дууссаны дараа `mutants/`-ийг устгана). mutmut **ногоон baseline** шаарддаг — xfail-гүй бол AI-гийн жинхэнэ алдааг илрүүлсэн тестүүдээс болж `failed to collect stats` гэж зогссон.

| Багц | Алагдсан | Амьд: мессеж | Амьд: бусад | Амьд үлдсэн бусад мутантын жишээ | Файл |
|---|---|---|---|---|---|
| Pynguin | 50 / 107 (46.7%) | 25 | 32 | `score >= 90 → > 90` зэрэг заагийн шилжилт; `gpa`: `/ len → * len` (бүх дуудлага 1 элементтэй жагсаалт!) | `results/mutmut-pynguin.txt` |
| Hypothesis | 50 / 107 (46.7%) | 25 | 32 | заагийн шилжилт, `scholarship`-ийн `and → or`; **`att < 0 and att > 10`** (ирцийн шалгалт бүхэлдээ устсан) | `results/mutmut-hypothesis.txt` |
| AI 1 (хариу 1) | 81 / 107 (75.7%) | 25 | 1 | `lab > 50 → lab > 51` | `results/mutmut-ai1-iter0.txt` |
| AI 1 + давталт | **107 / 107** | 0 | 0 | — | `results/mutmut-ai1-iter1.txt` |
| AI 2 (хариу 1) | 81 / 107 (75.7%) | 25 | 1 | `lab > 50 → lab > 51` | `results/mutmut-ai2-iter0.txt` |
| AI 2 + давталт | **107 / 107** | 0 | 0 | — | `results/mutmut-ai2-iter1.txt` |

**Хамралтын хүснэгттэй зөрж байна уу? — Тийм, эрс.** Line/Branch бүгдэд 100% (ялгаагүй), харин mutation score 47%-аас 100% хүртэл. Мөн mutation score алдаа олдоцтой ч давхцахгүй: хамгийн бага оноотой хоёрын нэг (Hypothesis) алдааг олсон, нөгөө нь (Pynguin) олоогүй.

- **Pynguin:** `pytest.raises(ValueError)` санамсаргүй «хог» оролтоор (−3310.57, 972.8) шалгалтын салбарыг хамардаг тул `and/or` мутантыг алдаг ч заагаас хол тул `>= → >`, `90 → 91` шилжилтийг ялгахгүй.
- **Hypothesis:** монотон, гаралтын олонлог зэрэг ерөнхий хууль заагийн тодорхой утгыг (90, 3.8, 15) кодлодоггүй — `>= 90 → > 90` мутантад ч монотон хэвээр. Хамгийн сонирхолтой нь `att < 0 and att > 10` (ирцийн шалгалт алга болсон) мутант амьд үлдсэн: үүнийг илрүүлэх цорын ганц шинж чанар (#11, өргөн мужийн гэрээ) нуугдсан алдаанаас болж аль хэдийн **xfail** — мутант түүнийг «илүү» унагаж чадахгүй. **xfail болсон тест mutant алах чадвараа алддаг.**
- **AI:** зааг утга бүрийг тодорхой `==`-оор тулгасан тул эхнээсээ 81; үлдсэн 25 нь мессеж — Лаб 11-д харсан «assertion-ы хүч» асуудал. Давталтын дараах 100% нь спецификацид байхгүй мессежийн текстийг бэхэлсэнээр олдсон (AI-ууд өөрсдөө ч энэ нь over-specification гэж анхааруулсан).

## Дүгнэлт

Дөрвөн багц бүгд Line 100% / Branch 100%-д хүрсэн ч нуугдсан алдааг Pynguin олоогүй, Hypothesis ба хоёр AI олсон — хамралт нь аль мөр ажилласныг л хэмждэг, гаралт зөв эсэхийг биш гэдэг Лаб 9-ийн дүгнэлт энд дахин батлагдав. Ялгааг тодорхойлсон зүйл нь **oracle**: Pynguin одоогийн зан төлөвийг assertion болгодог тул алдааг «зөв» гэж бэхэлсэн, харин Hypothesis-ийн шинж чанар ба AI-гийн тестүүд хүлээгдэх утгаа спецификациас авсан. Mutation score (Лаб 11-ийн PIT-ийн санаа) хамралтаас хамаагүй мэдрэмтгий байв — ижил 100% хамралттай багцууд 50/107-оос 107/107 хүртэл зөрсөн, гэвч хамгийн бага оноотой Hypothesis алдааг олсон тул mutation score ч «алдаа олох чадвар»-ыг шууд хэмждэггүй. Pynguin-ий давуу тал нь хурд ба гар хүчгүй байдал (1 минутад 26 тест, 100% хамралт) — спецификацигүй legacy кодыг refactor хийхийн өмнө regression сүлжээ болгоход тохиромжтой, гэхдээ тестүүд нь уншигдахгүй, зааг утгад сул. Hypothesis нэг шинж чанараар олон зуун оролт шалгаж, shrinking хамгийн жижиг сөрөг жишээг (`lab=41`) өгснөөр алдааны байрлалыг шууд заасан; гэвч 0..100 инвариантыг жигд санамсаргүй үүсгэлт 500 жишээнд олоогүй, зөвхөн `target()` нэмсний дараа олдсон нь үүсгэгчийн тархалт шинж чанараас дутуугүй чухал гэдгийг харуулав. AI-ууд хамгийн уншигдахуйц, parametrize-тай тест бичиж, алдааг спецификаци ба кодын зөрчлөөс тест ажиллуулахаас ӨМНӨ нэрлэсэн — энэ нь спецификаци өгсөн үед л боломжтой, эс бөгөөс AI ч кодыг хуулж бичих байсан. Код ба спецификацийг хамт өгөхөд тестийн кодод hallucination гараагүй, харин зөвхөн спецификаци өгөхөд жижиг загвар `gpa`-г үсгэн дүн авна гэж зохиож 9 тест `TypeError`-оор унасан, хоёр AI хоёулаа зөвхөн хүчинтэй оролттой «хоосон» 0..100 тест бичсэн тул AI-гийн гаралтыг заавал ажиллуулж, хэмжиж шалгах шаардлагатай. Mutmut-ийн амьд мутантыг AI-д буцааж өгөх давталт хамгийн үр дүнтэй алхам болсон (хоёулаа нэг давталтаар 107/107), гэхдээ нэмсэн тестүүд нь спецификацид байхгүй мессежийн текстийг бэхэлсэн regression тест гэдгийг ухамсарлах хэрэгтэй. Иймд би спецификацигүй legacy кодод Pynguin-ийг, тодорхой гэрээ ба инварианттай домэйн логикт (онооны тооцоо, санхүү, parser) Hypothesis-ийг, өдөр тутмын хөгжүүлэлтэд AI-аар ноорог бичүүлж хүн хянаад coverage + mutation-оор давтахыг сонгоно — хамгийн бат бөх нь гурвын хослол.

## Дахин ажиллуулах

```bash
git clone https://github.com/Orgilsaikhan/F.CSA313-Lab-13.git && cd F.CSA313-Lab-13
python3.12 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
pytest -q                                            # 454 passed, 13 xfailed
pytest tests_hypothesis -q --runxfail                # Hypothesis-ийн сөрөг жишээнүүд
pytest tests_ai1 --cov=calc --cov-branch             # багц бүрийн хамралт
./scripts/mutmut_suite.sh tests_ai2                  # багц бүрийн mutation score
```

## Репо бүтэц

```
calc.py                      # бай модуль (starter, өөрчлөөгүй)
requirements.txt             # pytest, pytest-cov, hypothesis, pynguin, mutmut
pytest.ini                   # pythonpath = . (tests_*/-аас import calc)
tests_pynguin/test_calc.py   # Хэсэг A — Pynguin-ий үүсгэсэн 26 тест (засваргүй)
pynguin-report/              # Pynguin-ий тохиргоо, seed, statistics.csv
tests_hypothesis/            # Хэсэг B — 13 шинж чанар
tests_ai1/                   # Хэсэг C — AI 1 (Claude Sonnet 5.5): хариу 1 + давталт 1
tests_ai2/                   # Хэсэг C — AI 2 (Claude Haiku 5.5): хариу 1 + давталт 1
tests_blackbox/              # Хэсэг C нэмэлт — зөвхөн spec өгсөн (black-box) AI 1/AI 2 тест, hallucination
prompts/                     # AI бүрт илгээсэн prompt ба хариу (үг үсгээр)
scripts/mutmut_suite.sh      # багц тус бүрийн mutmut хэмжилт
results/                     # pytest / coverage / mutmut / pynguin гаралтууд
```
