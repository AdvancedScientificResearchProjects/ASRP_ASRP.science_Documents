**[English](EVIDENCE.md) | Русский**

[← Документы журнала](../README.ru.md) · [Указатель](README.ru.md)

<div align="center">

# Заявлено и показано

</div>

## Заявлено и показано

Журнал **самоизданный**, а репозиторий его **зеркалит**: он не проверяет научные утверждения статей (так сказано в его собственном отказе от ответственности). Таблица разделяет то, что *записано в репозитории*, *самоотчёт* (утверждение авторов или владельцев репозитория, которое нельзя проверить по одному репозиторию), *только заявлено* и *нет в репозитории*. У каждой строки есть путь к источнику и дословная цитата.

Inspira-X — не медицинское изделие, и ничто здесь не является медицинским советом.

<!-- visual:evidence -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="../guide/assets/evidence-mobile-light.ru.svg">
<source media="(max-width: 600px)" srcset="../guide/assets/evidence-mobile-dark.ru.svg">
<source media="(prefers-color-scheme: light)" srcset="../guide/assets/evidence-light.ru.svg">
<img src="../guide/assets/evidence-dark.ru.svg" width="100%" alt="Заявлено и показано. 001: средние до и после в одной группе, без группы сравнения и теста. 002: эссе без эксперимента. 003: предварительный сигнал, не доказательство; после поправки не значим">
</picture>
<!-- /visual -->

| Тема | Состояние | Источник (путь и дословная цитата) |
|---|---|---|
| Рецензирование журнала | записей о рецензировании нет | `metadata.yaml` “peer_review: not documented” |
| DOI | сверены с Crossref 2026-12-22: названия совпадают, тип записи `dataset`, ISSN нет | `metadata.yaml` “crossref_type: dataset” |
| 001: статистически значимый эффект, лучше других методов | только заявлено; статистический тест и группа сравнения не описаны | `documents/inspira-x/content.en.md` “The presence of a statistically significant positive impact on objectively evaluated breathing parameters was demonstrated.” |
| 001: эффект у пожилых «недостижим» другими методами | только заявлено; группа сравнения не описана | `documents/inspira-x/content.en.md` “which is practically unattainable with other correction methods” |
| 001: средние до и после (например SpO₂ 94,2 → 98,0, N=<!--n:a001_n-->77<!--/n-->) | самоотчёт, одна группа без группы сравнения, поэтому изменение нельзя приписать устройству; сырых данных в репозитории нет | `documents/inspira-x/content.en.md` “94.2 ± 1.9” |
| 002: реинкарнация как научная парадигма | только заявлено; статья сама это признаёт | `documents/reincarnation-interdisciplinary-research/content.en.md` “even in the absence of unambiguous empirical proof” |
| 002: пятый аспект | сама статья называет его спекулятивным | `documents/reincarnation-interdisciplinary-research/content.en.md` “openly and explicitly qualified by the authors as speculative” |
| 002: «scientifically verified reincarnation» | фраза из аннотации; ничто в статье этого не верифицирует | `documents/reincarnation-interdisciplinary-research/content.en.md` “scientifically verified reincarnation” |
| 003: эффект поля на плазму и дрожжи | самоотчёт: «confirmed, though preliminary, empirical line» | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “These two aspects we regard as a confirmed, though preliminary, empirical line of work.” |
| 003: общий вывод | самоотчёт: не доказательство | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “This is a reproducible but preliminary cross-system signal, not proof” |
| 003: её собственные отрицательные результаты | записаны в статье | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “The direct morphological test, however, did *not* confirm the prediction.” |
| 003: единственный значимый ослеплённый детектор (p = 0,027) | по словам статьи, не выдерживает поправку на множественность | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “after correction for multiplicity (Bonferroni over” |
| 003: внешнее воспроизведение | по словам статьи, исключено | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “independent reproduction by an external group from the published data is precluded” |
| 003: слепой опрос перципиента (один человек угадывает воздействие) | по словам статьи, на уровне случайности | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “does not distinguish treated from control above chance” |
| 003: слепая панель языковых моделей по снимкам растений | на уровне случайности (51%); аннотация об этом не говорит | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “the classes (51%, chance level)” |
| 003: величина эффектов | намного выше верхней оценки для наиболее обоснованного известного механизма слабых полей (радикальные пары, около 10 ppm); статья называет разрыв необъяснённым | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “this scale gap remains unexplained” |
| 003: этика плазменной линии | записи об одобрении и согласии доноров нет | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “contains no records of ethics-committee (IRB) approval” |
| 003: патент | заявка на рассмотрении; патент не выдан | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “no patent has been granted on it” |
| 003: предрегистрация дрожжей osf.io/vxkum | публично недоступна | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “Not publicly accessible at the time of report preparation (HTTP 401)” |

**Ещё не сделано, как это видно по репозиторию:** нет записей о рецензировании, редактуре или принятии; нет сырых данных ни для одной статьи; в 001 нет статистического метода и этического заявления; в 002 нет эксперимента (раздел 9 её русского PDF перечисляет предсказания P1–P4 как предложения); в 003 нет рандомизированного сравнения на растениях (все 13 ячеек запланированного исследования пусты, по её разделу 5); нет английского полного текста 002; ISSN не записан.

## Статья 001: числа и таблицы

`tools/facts.py` пересчитывает столбец процентов трёх таблиц изменений статьи 001 по собственным значениям «до» и «после» каждой строки (допуск 0,5 процентного пункта; строка mMRC, где значение «после» — диапазон, пропущена). За основу ниже взято значение «до», как в таблице 1 статьи. <!-- claim:s-jrn-001-five-of-twelve -->Из **<!--n:tables_checked-->12<!--/n-->** проверенных строк не пересчитываются **<!--n:tables_bad-->5<!--/n-->**:<!-- /claim:s-jrn-001-five-of-twelve -->

| Таблица | Строка | Указанное изменение, % | Пересчёт по значениям строки |
|---|---|---:|---:|
| Таблица 2 (n=31) | QoL (0–100), 58,7 → 74,9 | <!--n:t2_qol_stated-->19.11<!--/n-->% | <!--n:t2_qol_calc-->27.6<!--/n-->% |
| Таблица 3 (пожилые, n=28) | RR, 17,4 → 12,6 | <!--n:t3_rr_stated-->32.00<!--/n-->% | <!--n:t3_rr_calc-->27.6<!--/n-->% |
| Таблица 3 (пожилые, n=28) | QoL, 55,1 → 73,4 | <!--n:t3_qol_stated-->28.48<!--/n-->% | <!--n:t3_qol_calc-->33.2<!--/n-->% |
| Таблица 3 (пожилые, n=28) | HR, 82,3 → 73,8 | <!--n:t3_hr_stated-->10.89<!--/n-->% | <!--n:t3_hr_calc-->10.3<!--/n-->% |
| Таблица 3 (пожилые, n=28) | FEV1, 74,2 → 82,1 | <!--n:t3_fev_stated-->10.11<!--/n-->% | <!--n:t3_fev_calc-->10.6<!--/n-->% |

Все <!--n:t1_checked-->6<!--/n--> строк таблицы 1 пересчитываются. Значения таблицы 3 следуют другому правилу: это изменение, делённое на середину между «до» и «после». QoL из таблицы 2 не подходит ни к одному правилу. Сама статья правила не называет. Они перечислены в [Открытых вопросах](OPEN.ru.md).

## Статья 003: заголовок и самые слабые доказательства

Аннотация 003 начинается с частот сгустков плазмы 78%, 65% и 41% и называет анализ ослеплённым. <!-- claim:f-chrono-abstract-unblinded-as-blinded -->По собственному разделу методов статьи они получены в *неослеплённом* проходе, и статья называет риск: “label priming: a model that sees the channel designation tends to "confirm" the expected hypothesis” (`documents/chrono-regulatory-hyperbolic-field/content.en.md`, раздел 3.1).<!-- /claim:f-chrono-abstract-unblinded-as-blinded --> Решающим протоколом названо ослеплённое сравнение, но каждому каналу в нём всегда соответствовала одна и та же буква. Лучший ослеплённый детектор, 57,9% при уровне случайности 33,3%, — тот самый с p = 0,027, который теряет значимость после поправки. Результат по дрожжам опирается на два цикла из трёх, а цикл 1 меняет порядок на обратный. Растительную часть сама статья называет предварительной и неподтверждающей.

## Что авторы отмечают сами

И 002, и 003 обозначают пределы собственных утверждений, и репозиторий хранит эти пометки дословно в Markdown-файлах: 002 называет пятый аспект спекулятивным и пишет, что материал о гиперболическом поле взят как теоретическая рамка; в 003 есть разделы «Ограничения» (8), «Этика» (10) и «Конфликт интересов» (11). Этот хаб повторяет их как утверждения авторов. Собственные оговорки хаба — на карточках статей, на этой странице и в [Открытых вопросах](OPEN.ru.md).
