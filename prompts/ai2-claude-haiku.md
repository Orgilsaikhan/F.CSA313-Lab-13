# AI 2 — Claude Haiku 5.5 (шинэ, контекстгүй чат сесс)

Тохиргоо: AI 1-тэй **яг ижил** — шинэ сесс, хэрэгсэлгүй (кодыг ажиллуулах, файл унших боломжгүй), зөвхөн доорх prompt + `calc.py`-гийн бүтэн текст (толгойн docstring-спецификацитай нь). Ялгаа нь зөвхөн загвар (Haiku — жижиг, хурдан загвар; AI 1 нь Sonnet) ба хавтасны нэр `tests_ai2/`.

## Prompt 1 (эхний үүсгэлт)

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.
>
> ```python
> <calc.py-гийн бүтэн текст>
> ```

Нэмэлт техникийн шаардлага (англиар): модуль `calc` нэрээр импортлогдоно, тест `tests_ai2/` хавтсанд, project root-оос `pytest`-ээр ажиллана; нэг файл буцаа.

## Хариу 1

Тестийн файл: [`tests_ai2/test_calc_ai2.py`](../tests_ai2/test_calc_ai2.py) (AI-гийн текстийг засваргүй хуулсан; дараа нь зөвхөн 2 тохиолдлыг `# [Lab13 засвар]` тайлбартайгаар `xfail(strict=True)` болгосон).

AI-гийн тэмдэглэлүүд (үг үсгээр, англиар):

- The spec says lab is 0-40, but `total_score` checks `lab > 50`. Lab values 41-50 are accepted, and the maximum sum becomes 110, which breaks the "0-100" guarantee. The `lab=41` and `lab=50` cases fail on the current code, which is the intended signal.
- Plain `pytest` from the project root may fail with `ModuleNotFoundError: calc`, because `tests_ai2/` is put on `sys.path` rather than the root. Use `python -m pytest`, or add `pythonpath = .` to a `pytest.ini`.
- `gpa` returns floats, so the tests compare with `pytest.approx` rather than exact equality.
- The validation order in `scholarship` is checked before the violation flag, and the tests cover that order.
- I did not run these tests, since no tools were used for the work.

## Prompt 2 (хэмжүүрээр давтах — mutmut-ийн амьд мутантууд)

Хамралт аль хэдийн Line 39/39, Branch 30/30 = 100% тул «дутуу мөр» байхгүй — AI 1-тэй ижил аргаар дараагийн түвшний хэмжүүр болох mutation score-ийг (mutmut) өгсөн. Амьд мутантууд AI 1-ийнхтэй **яг ижил 26** байсан. Илгээсэн мессеж (англиар, үг үсгээр):

> I ran your file. Result: 65 passed, 2 failed — exactly the 2 lab cases you predicted (lab 41 and lab 50 in test_total_score_out_of_range_raises). I am NOT allowed to change calc.py, so I marked those 2 with @pytest.mark.xfail(strict=True) and the suite is green.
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
> Please write ADDITIONAL tests that kill as many of these surviving mutants as possible, without duplicating the first file. Reply with exactly ONE new complete file `tests_ai2/test_calc_ai2_iter1.py` in a single ```python block (import calc the same way), followed by at most 5 short bullet notes — including whether any survivor cannot or should not be killed, and why.

## Хариу 2

Тестийн файл: [`tests_ai2/test_calc_ai2_iter1.py`](../tests_ai2/test_calc_ai2_iter1.py) (засваргүй — анхнаасаа 21/21 ногоон).

AI-гийн тэмдэглэлүүд (үг үсгээр):

- Message checks use `str(excinfo.value) ==` rather than `pytest.raises(match=...)`. `match` uses `re.search`, so it would still pass for the `XX<msg>XX` mutants.
- The `lab` 51, 51.5 and 60 cases pass on the current code because it raises for them. They do not depend on the lab-41/50 bug, so the xfail markers from the first file are not affected.
- The message survivors are killable, not equivalent mutants. The spec does not define the message wording, though, so these tests pin the exact text. If the course only requires `ValueError`, drop this group rather than keep over-specified tests.
- I did not run this file or mutmut, so the kill count is unverified. The Cyrillic strings were typed in by hand, so compare them byte-for-byte against `calc.py` before relying on them.

Үр дүн: mutmut 81/107 → **107/107**, Line/Branch 100% → 100%.
