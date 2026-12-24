**[English](JOURNAL.md) | Русский**

[← Документы журнала](../README.ru.md) · [Оглавление](README.ru.md)

# Журнал и этот хаб

## Что это за журнал

ASRP.science — собственный журнал Advanced Scientific Research Projects LLC (ASRP). ASRP публикует в нём собственные исследования, поэтому журнал **самоиздаваемый**. Записей о рецензировании в репозитории нет: ни рецензента, ни редактора, ни отчёта, ни дат подачи и принятия.

| Вопрос | Ответ | Откуда |
|---|---|---|
| <!-- claim:s-jrn-doi-prefix -->Издатель | Advanced Scientific Research Projects LLC, префикс DOI <!--n:doi_prefix-->10.66082<!--/n--> | Crossref, сверено 2026-12-22<!-- /claim:s-jrn-doi-prefix --> |
| Другие организации | если в статье названа другая организация, это слова статьи; они не устанавливают корпоративный контроль или принадлежность патентных прав | заметка хаба |
| <!-- claim:s-jrn-crossref-dataset -->Тип записи в Crossref | `dataset`, контейнер «ASRP Science» | Crossref, сверено 2026-12-22<!-- /claim:s-jrn-crossref-dataset --> |
| <!-- claim:s-jrn-no-issn -->ISSN | не записан | Crossref, сверено 2026-12-22<!-- /claim:s-jrn-no-issn --> |
| Рецензирование | не задокументировано | в репозитории нет записей |
| Название на страницах статей | ASRP Journal of Ontology & Complex Systems | asrp.science, сверено 2026-07-19 |

DOI обозначает работу. Он не говорит о том, что работа прошла рецензию или что её результат верен.

## Что хранит хаб

В хабе статей: <!--n:articles-->3<!--/n-->; полный текст в Markdown на английском и русском есть у <!--n:full_text-->2<!--/n-->. У статьи 002 в Markdown только аннотация на двух языках и русский PDF на <!--n:pdf_002_pages-->34<!--/n--> страницы. Всего файлов PDF: <!--n:pdfs-->3<!--/n-->. Черновые записи базы журнала здесь не публикуются.

PDF статьи 003 лежат на её [странице](https://asrp.science/en/articles/hyperbolic-field-chrono-regulatory-effects), а не здесь.

В каждой папке `documents/<slug>/` лежат:

- `README.md` и `README.ru.md` — карточка статьи;
- `content.en.md` и `content.ru.md` — текст или аннотация, если так указано в карточке;
- `metadata.yaml` — DOI, даты и раскрытия;
- `pdf/` и `images/` — исходные PDF и рисунки, если они здесь хранятся.

## Правило DOI

DOI записывается сюда только после сверки с записью Crossref (`api.crossref.org/works/<doi>`). DOI — ключ статьи; номера выпусков ненадёжны (см. [Открытые вопросы](OPEN.ru.md)).

## Даты

<!-- visual:timeline -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="../guide/assets/timeline-mobile-light.ru.svg">
<source media="(max-width: 600px)" srcset="../guide/assets/timeline-mobile-dark.ru.svg">
<source media="(prefers-color-scheme: light)" srcset="../guide/assets/timeline-light.ru.svg">
<img src="../guide/assets/timeline-dark.ru.svg" width="100%" alt="Даты трёх статей с 2025-09-13 по 2026-07-19">
</picture>
<!-- /visual -->

Даты одной статьи не всегда совпадают: в шапке статьи 001 стоит 2025 год, а в базе журнала она датирована 2026 годом.
