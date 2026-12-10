# AI 1 — Claude Sonnet 5.5 (шинэ, контекстгүй чат сесс)

Тохиргоо: шинэ сесс, хэрэгсэлгүй (кодыг ажиллуулах, файл унших боломжгүй) — чат цонхонд код буулгасантай ижил нөхцөл.
AI-д өгсөн нь зөвхөн доорх prompt + `calc.py`-гийн бүтэн текст (толгойн docstring-спецификацитай нь).

## Prompt 1 (эхний үүсгэлт)

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.
>
> ```python
> <calc.py-гийн бүтэн текст>
> ```

Нэмэлт техникийн шаардлага (англиар): модуль `calc` нэрээр импортлогдоно, тест `tests_ai1/` хавтсанд, project root-оос `pytest`-ээр ажиллана; нэг файл буцаа.

## Хариу 1

Тестийн файл: [`tests_ai1/test_calc_ai1.py`](../tests_ai1/test_calc_ai1.py) (засваргүй, үг үсгээр нь хуулсан).

AI-гийн тэмдэглэлүүд (үг үсгээр, англиар):

- Bug found: `total_score` accepts lab up to 50 (code says `lab > 50`), but the spec and its own message say 0-40. Tests for lab 40.01, 41 and 50 will fail. Without the fix the return value can reach 110, which breaks the "always 0-100" rule.
- The other functions match the spec, including the boundaries 59.99, 69.99, 79.99, 89.99 and 100. The tests there should pass.
- `gpa` uses float division, so I compared with `pytest.approx` instead of `==`.
- I didn't test NaN, None, strings, or bool inputs, because the spec doesn't define them.
- Fixes are very likely needed in `calc.py` for the lab check (`lab > 40`) and in the docstring or messages. Run `pytest tests_ai1/` from the project root.

## Prompt 2 (хэмжүүрээр давтах — mutmut-ийн амьд мутантууд)

Хамралт аль хэдийн Line 39/39, Branch 30/30 = 100% тул «дутуу мөр» байхгүй — дараагийн түвшний хэмжүүр болох mutation score-ийг (mutmut) AI-д өгсөн. Илгээсэн мессеж (англиар, үг үсгээр):

> I ran your file. Result: 93 passed, 4 failed — exactly the 4 lab-over-40 cases you predicted (lab 40.01, 41, 50 and total_score(10, 50, 10, 10, 30)). I am NOT allowed to change calc.py, so I marked those 4 with @pytest.mark.xfail(strict=True) and the suite is green.
>
> Coverage with your tests: calc.py line 39/39 = 100%, branch 30/30 = 100% — there are no missing lines. So I measured the next level with mutation testing (mutmut 3). 107 mutants, 81 killed, 26 SURVIVED:
>
> - 25 survivors only change the ValueError MESSAGE, in all 6 raise statements. For each message mutmut tried: ValueError(None), "XX<msg>XX", all-lowercase, all-UPPERCASE. The original messages are:
>   letter_grade: f"Оноо 0-100 хооронд байх ёстой: {score}"   (only the None variant survived here)
>   gpa:          "Дүнгүй голч бодох боломжгүй"
>   scholarship:  "Буруу оролт"
>   total_score:  "Ирц 0-10 хооронд", "Лаб 0-40 хооронд", "Сорил 0-10 хооронд", "Шалгалт 0-30 хооронд"
> - 1 survivor in total_score:   `if lab < 0 or lab > 50:`  →  `if lab < 0 or lab > 51:`
>
> Please write ADDITIONAL tests that kill as many of these surviving mutants as possible, without duplicating the first file. Reply with exactly ONE new complete file `tests_ai1/test_calc_ai1_iter1.py` in a single ```python block (import from calc the same way), followed by at most 5 short bullet notes — including whether any survivor cannot or should not be killed, and why.

## Хариу 2

Тестийн файл: [`tests_ai1/test_calc_ai1_iter1.py`](../tests_ai1/test_calc_ai1_iter1.py) (засваргүй — анхнаасаа 24/24 ногоон).

AI-гийн тэмдэглэлүүд (үг үсгээр):

- Kills 25 message survivors (all variants) and the `lab > 51` mutant, using exact `str(exc)` equality (not `match=`, which would let `XX...XX` and `None` partly slip through). The lab 51 case passes on the current buggy code and on a fixed one.
- Caveat: the spec does not define message text. These tests pin current wording, so they act as regression tests and will break if someone rewords a message. If the grader treats messages as non-contractual, these kills are somewhat artificial.
- Possible equivalents: the `ValueError(None)` mutant is only killed because `str(ValueError(None))` is `"None"`, so don't rely on `e.value.args`. Lowercase/UPPERCASE mutants of messages with no letters would be equivalent, but all of these messages contain Cyrillic letters, so none are equivalent.
- The `lab > 50` -> `> 51` mutant is only killed by values strictly above 51. Values 40.01 to 51 are already xfail in file 1 (bug), so after the code is fixed, mutant `> 41` would survive unless you also test 41 (it is in file 1 and currently xfailed).
- `total_score` exceptions with the message-check on lab=40.01..50 are deliberately omitted: they fail on the current code, so they would need xfail as well.

Үр дүн: mutmut 81/107 → **107/107**, Line/Branch 100% → 100%.
