---
tags:
  - ap1
  - systemtechnik
  - virtualisierung
  - hypervisor
---

## Was unterscheidet einen Typ-1-Hypervisor von einem Typ-2-Hypervisor? Nennen Sie jeweils ein Produktbeispiel und ein typisches Einsatzszenario.

=== "Deutsch"
    - **Typ-1-Hypervisor (*Bare-Metal*):** läuft **direkt auf der physischen Hardware** ohne Host-Betriebssystem; sehr geringer **Overhead**, hohe Performance, Stabilität und Isolation.
      - *Produktbeispiel:* **VMware ESXi** *(auch Microsoft Hyper-V, Proxmox VE)*.
      - *Einsatzszenario:* **Rechenzentren / produktive Server-Virtualisierung** (z. B. Betrieb mehrerer Unternehmensserver auf einem Host).
    - **Typ-2-Hypervisor (*Hosted*):** läuft als **Anwendung auf einem installierten Host-Betriebssystem** (z. B. Windows, Linux, macOS); höherer **Overhead** und geringere Performance, dafür einfache Einrichtung.
      - *Produktbeispiel:* **Oracle VirtualBox** *(auch VMware Workstation / Fusion)*.
      - *Einsatzszenario:* **Test-, Entwicklungs- und Lernumgebungen** auf Desktop-PCs/Laptops (z. B. Ausprobieren anderer Betriebssysteme).

=== "Русский"
    - **Гипервизор 1-го типа (*Bare-Metal*):** работает **напрямую на физическом оборудовании** без хостовой ОС; минимальный **Overhead**, высокая производительность, стабильность и изоляция.
      - *Пример продукта:* **VMware ESXi** *(также Microsoft Hyper-V, Proxmox VE)*.
      - *Типичный сценарий:* **дата-центры / продуктивная виртуализация серверов** (например, запуск нескольких корпоративных серверов на одном хосте).
    - **Гипервизор 2-го типа (*Hosted*):** запускается как **приложение поверх установленной хостовой ОС** (например, Windows, Linux, macOS); выше **Overhead** и ниже производительность, но проще в установке и настройке.
      - *Пример продукта:* **Oracle VirtualBox** *(также VMware Workstation / Fusion)*.
      - *Типичный сценарий:* **среды тестирования, разработки и обучения** на десктопах/ноутбуках (например, запуск других ОС для экспериментов).
