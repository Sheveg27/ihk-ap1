# IHK AP1 — Fragen & Antworten (DE / RU)

Локальная база карточек для подготовки к экзамену IHK AP1 на базе MkDocs Material.
Опубликованный сайт: `https://sheveg27.github.io/ihk-ap1/`

## Алгоритм: от новой карточки до публикации

1. Перейти в каталог проекта:

   ```bash
   cd /d/Python/AP1
   ```

2. Добавить карточку в конец `inbox.md` вручную по шаблону ниже либо дописать готовый пакет из чата:

   ```bash
   printf '\n' >> inbox.md
   cat inbox-batch-1.md >> inbox.md
   ```

3. Нарезать `inbox.md` на файлы `docs/<topic>/<slug>.md` и обновить `nav:` в `mkdocs.yml`:

   ```bash
   uv run python split_inbox.py
   ```

4. Проверить строгую сборку (при необходимости — открыть локальный сервер на `http://127.0.0.1:8000/`):

   ```bash
   uv run mkdocs build --strict
   uv run mkdocs serve
   ```

5. Зафиксировать изменения и отправить в `main`:

   ```bash
   git add inbox.md docs/ mkdocs.yml
   git commit -m "feat: add AP1 cards"
   git push origin main
   ```

6. Дождаться завершения workflow `.github/workflows/docs.yml` (в CI повторно выполняются `split_inbox.py`, `mkdocs build --strict` и деплой):

   ```bash
   gh run watch --exit-status
   ```

7. Открыть `https://sheveg27.github.io/ihk-ap1/` (если браузер показывает старую версию — обновить через `Ctrl+F5`). При ошибке сборки посмотреть лог: `gh run view --log-failed`.

