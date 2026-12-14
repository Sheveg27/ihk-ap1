---
tags:
  - ap1
  - datenbanken
  - sql
  - transaktionen
  - acid
---

## Erklären Sie die ACID-Eigenschaften einer Datenbanktransaktion und warum sie wichtig sind.

=== "Deutsch"
    - **Atomicity (Atomarität):** Eine Transaktion wird vollständig oder gar nicht ausgeführt (*Alles-oder-nichts-Prinzip*); bei Fehlern erfolgt ein `ROLLBACK`.
    - **Consistency (Konsistenz):** Die Datenbank wechselt nur von einem gültigen Zustand in den nächsten und hält alle Integritätsregeln (z. B. Constraints, Fremdschlüssel) ein.
    - **Isolation:** Gleichzeitige Transaktionen beeinflussen sich nicht gegenseitig (Schutz vor z. B. *Dirty Reads*, *Lost Updates* und *Race Conditions*).
    - **Durability (Dauerhaftigkeit):** Nach einem `COMMIT` bleiben Änderungen auch bei Stromausfall oder Systemabsturz dauerhaft gespeichert (z. B. über Transaktionslogs / WAL).

    **Bedeutung:** ACID verhindert inkonsistente Datenbestände, Teilbuchungen und Datenverlust bei Parallelzugriffen sowie Systemabstürzen.

=== "Русский"
    - **Atomicity (атомарность):** транзакция выполняется полностью либо не выполняется вовсе (принцип «всё или ничего»); при ошибке выполняется `ROLLBACK`.
    - **Consistency (согласованность):** база данных переходит только из одного допустимого состояния в другое с соблюдением всех правил целостности (например, Constraints, внешние ключи).
    - **Isolation (изолированность):** параллельные транзакции не мешают друг другу (защита от *Dirty Reads*, *Lost Updates* и *Race Conditions*).
    - **Durability (долговечность):** после `COMMIT` изменения сохраняются даже при отключении питания или сбое системы (например, через журналы транзакций / WAL).

    **Значение:** ACID предотвращает несогласованность данных, частичное выполнение операций и потерю подтверждённых записей при параллельной работе и сбоях.
