# IHK AP1 — Fragen & Antworten (DE / RU)

Публичная база карточек для подготовки к экзамену IHK AP1 на базе MkDocs Material.
Опубликованный сайт: `https://sheveg27.github.io/ihk-ap1/`

## Режим тренировки (Trainer)

На странице `Trainer` (`/ihk-ap1/trainer/`) доступны:

- живой поиск по тексту вопроса и тегам, фильтрация по теме и тегу, сортировка таблицы;
- запуск очереди тренировки (`Тренировать (K)` или клик по вопросу в таблице), опциональное перемешивание (*Fisher–Yates shuffle*) и продолжение незавершённой сессии (`window.sessionStorage`);
- режим *Active Recall* со скрытием ответа до нажатия кнопки или клавиши `Space`;
- горячие клавиши на странице карточки: `Space` (показать / скрыть ответ), `ArrowLeft` / `ArrowRight` (предыдущая / следующая карточка), `Escape` (завершить тренировку).

## Алгоритм: от новой карточки до публикации

1. Перейти в каталог проекта:

   ```bash
   cd /d/Python/AP1
   ```

2. Добавить карточки в конец `inbox.md` вручную по шаблону ниже либо дописать готовый пакет из чата:

   ```bash
   printf '\n' >> inbox.md
   cat inbox-batch-1.md >> inbox.md
   ```

3. Сгенерировать страницы `docs/<topic>/<slug>.md`, `docs/trainer.md`, очистить устаревшие карточки и обновить `nav:` в `mkdocs.yml`:

   ```bash
   uv run python -m ap1_site
   ```

4. Выполнить базовые проверки и строгую сборку сайта (при необходимости — открыть локальный сервер на `http://127.0.0.1:8000/`):

   ```bash
   uv run ruff check src tests
   uv run mypy --strict src tests
   uv run pytest
   uv run mkdocs build --strict
   uv run mkdocs serve
   ```

5. Зафиксировать изменения и отправить в `main`:

   ```bash
   git add inbox.md docs/ mkdocs.yml
   git commit -m "feat: add AP1 cards"
   git push origin main
   ```

6. Дождаться завершения workflow `.github/workflows/docs.yml`:

   ```bash
   gh run watch --exit-status
   ```

7. Открыть `https://sheveg27.github.io/ihk-ap1/` (при кэшировании старой версии обновить страницу через `Ctrl+F5`). При ошибке сборки посмотреть лог: `gh run view --log-failed`.

## Формат карточки в `inbox.md`

Парсер работает в режиме Fail-Closed: разрешены строго поля `topic`, `slug`, `tags` (с обязательным тегом `ap1`), заголовок вопроса `## ` и секции `### DE` / `### RU`.

```markdown
<!-- card -->
topic: algorithmen
slug: bubble-vs-merge-sort
tags: [ap1, algorithmen, sortierung, zeitkomplexitaet]

## Erklären Sie Prinzip und Zeitkomplexität von Bubble Sort und Merge Sort.

### DE
- **Bubble Sort:** ...

### RU
- **Bubble Sort:** ...
```
