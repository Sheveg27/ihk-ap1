---
tags:
  - ap1
  - softwareentwicklung
  - backup
  - datensicherung
---

## Erklären Sie die 3-2-1-Backup-Strategie und den Unterschied zwischen Vollbackup, differentiellem und inkrementellem Backup.

=== "Deutsch"
    **3-2-1-Regel:** **3** Datenkopien (Original + 2 Backups) auf **2** unterschiedlichen Speichermedien, davon **1** Kopie extern (räumlich getrennt).

    - **Vollbackup:** sichert alle Daten vollständig und setzt das Archivbit zurück; Restore aus diesem Backup.
    - **Differentielles Backup:** sichert Änderungen seit dem **letzten Vollbackup**, Archivbit bleibt gesetzt; Restore: letztes Vollbackup + letztes differentielles Backup.
    - **Inkrementelles Backup:** sichert Änderungen seit dem **letzten beliebigen Backup**, Archivbit wird zurückgesetzt; Restore: letztes Vollbackup + alle folgenden inkrementellen Backups.

=== "Русский"
    **Правило 3-2-1:** **3** копии данных (оригинал + 2 бэкапа) на **2** разных типах носителей, из них **1** копия внешняя (территориально отдельно).

    - **Vollbackup:** сохраняет все данные целиком и сбрасывает архивный бит; восстановление из этой копии.
    - **Differentielles Backup:** сохраняет изменения с **последнего Vollbackup**, архивный бит остаётся; восстановление: последнее Vollbackup + последнее дифференциальное.
    - **Inkrementelles Backup:** сохраняет изменения с **последнего любого бэкапа**, архивный бит сбрасывается; восстановление: последнее Vollbackup + все последующие инкрементальные.
