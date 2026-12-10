# Нэмэлт туршилт — зөвхөн спецификаци (black-box), AI 1 ба AI 2

Зорилго: AI-д **хэрэгжүүлэлтийг харуулахгүй**, зөвхөн docstring-спецификаци + функцийн толгойг (`def ...: ...`) өгөхөд юу болохыг харах — TDD-д код бичигдэхээс өмнө тест бичдэгтэй ижил нөхцөл. Спецификацид бичигдээгүй зүйлийг (параметрийн төрөл, дотоод бүтэц) AI таах шаардлагатай болдог тул hallucination энд гарах магадлалтай.

Тохиргоо: AI 1 = Claude Sonnet 5.5, AI 2 = Claude Haiku 5.5 — хоёулаа шинэ, хэрэгсэлгүй чат сесс (үндсэн туршилттай ижил). Prompt нь үндсэн prompt-той ижил; ялгаа нь зөвхөн кодын хэсэг:

## Prompt (хоёр AI-д ижил)

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.
>
> ```python
> """ <calc.py-гийн толгойн docstring бүтнээрээ — СПЕЦИФИКАЦИ (oracle) ...> """
>
> def letter_grade(score): ...
> def gpa(scores): ...
> def scholarship(gpa_val, credits, has_violation): ...
> def total_score(att, lab, quiz1, quiz2, exam): ...
> ```

Нэмэлт техникийн шаардлага (англиар): хэрэгжүүлэлт байхгүй (бие нь `...`), бодит модуль `calc` нэрээр импортлогдоно, тест `tests_blackbox/` хавтсанд; нэг файл буцаа.

## AI 1 (Sonnet) хариу → [`tests_blackbox/test_ai1_blackbox.py`](../tests_blackbox/test_ai1_blackbox.py)

119 тест. Анхны ажиллуулалт: 117 passed, **2 failed** (`lab=40.01`, `lab=41` → DID NOT RAISE) — хоёулаа жинхэнэ алдаа.

AI-гийн тэмдэглэлүүд (үг үсгээр):

- Expected values come only from the docstring spec. Most boundary pairs (89.99/90, 3.79/3.8, 14/15 credits and so on) should expose any off-by-one or `>` vs `>=` bug.
- I assumed `gpa()` takes numeric scores, converts each with the letter-grade mapping, and raises ValueError for out-of-range scores. The spec doesn't say so outright, so if `gpa` takes letters instead, adjust `test_gpa_*`.
- The `scholarship` range-error tests use `has_violation=False`. The spec doesn't say whether a violation or a range error is checked first, so I didn't test that case.
- `total_score` has a sum test, a per-component "counted once" test and an always-0-100 test. Together they should catch a wrong weight, a double-counted component or a missing clamp.
- I left out NaN and non-numeric inputs because the spec doesn't define them. The file adds the project root to `sys.path`, so `pytest` works from the root with `calc.py` there.

## AI 2 (Haiku) хариу → [`tests_blackbox/test_ai2_blackbox.py`](../tests_blackbox/test_ai2_blackbox.py)

100 тест. Анхны ажиллуулалт: 90 passed, **10 failed** — 9 нь `gpa`-д үсэг (`["A", "B"]`) өгсөн **hallucination** (`TypeError`), 1 нь `lab=41` жинхэнэ алдаа.

AI-гийн тэмдэглэлүүд (үг үсгээр):

- The tests are derived from the docstring spec only. They cover boundary values, ValueError error paths, and parametrize throughout.
- `total_score` is checked over all 32 min/max boundary combinations, including the 0-100 range guarantee, so it is the most likely place for the planted bug to show up.
- `gpa` is assumed to take letter grades (for example `["A", "B"]`). If it takes a different type, the tests need adjusting.
- Behaviour for invalid letters or wrong types is not in the spec, so it is not tested.
- The file adds the project root to `sys.path`, so run `pytest` from the project root. The file has not been executed, since the implementation was not available.
