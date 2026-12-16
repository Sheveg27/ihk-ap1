---
tags:
  - ap1
  - hardware
  - uefi
  - bios
---

## Beschreiben Sie die vier Hauptphasen des Bootvorgangs eines PCs mit UEFI-Firmware. Welchen Vorteil bietet UEFI gegenüber dem klassischen BIOS?

=== "Deutsch"
    **Vier Hauptphasen:**
    1. **Einschalten & POST (Firmware-Phase):** UEFI führt den Selbsttest (*Power-On Self-Test*) durch, initialisiert Hardware (CPU, RAM) und lädt Basis-Treiber.
    2. **Boot-Manager & Bootloader:** UEFI liest die **EFI-Systempartition (ESP)**, prüft ggf. Signaturen (**Secure Boot**) und startet den OS-Bootloader.
    3. **Kernel-Start:** Der Bootloader lädt den **Betriebssystem-Kernel** (samt Treibern) in den RAM und übergibt die Kontrolle.
    4. **OS-Start (User Space):** Der Kernel startet Systemdienste sowie Benutzeroberfläche und gibt das System zur Anmeldung frei.

    **Vorteile gegenüber BIOS:** **Secure Boot** (Schutz vor manipulierten Bootloadern), **GPT-Unterstützung** (Datenträger > 2 TB statt MBR-Limit), **grafische Oberfläche mit Maussteuerung**, schnellere Bootzeiten sowie native 64-Bit- und Netzwerk-/Treiberunterstützung.

=== "Русский"
    **Четыре основные фазы:**
    1. **Включение и POST (фаза прошивки):** UEFI выполняет самотестирование (*Power-On Self-Test*), инициализирует оборудование (CPU, RAM) и загружает базовые драйверы.
    2. **Boot-Manager и Bootloader:** UEFI читает **EFI-Systempartition (ESP)**, при необходимости проверяет подписи (**Secure Boot**) и запускает загрузчик ОС.
    3. **Запуск ядра (Kernel-Start):** загрузчик помещает **ядро ОС** (вместе с драйверами) в RAM и передаёт ему управление.
    4. **Запуск ОС (User Space):** ядро запускает системные службы и пользовательский интерфейс, после чего открывается вход в систему.

    **Преимущества перед BIOS:** **Secure Boot** (защита от подменённых загрузчиков), поддержка **GPT** (диски > 2 TB вместо лимита MBR), **графический интерфейс с управлением мышью**, более быстрая загрузка, нативная 64-битная архитектура и поддержка сети/драйверов до старта ОС.
