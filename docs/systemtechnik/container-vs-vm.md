---
tags:
  - ap1
  - systemtechnik
  - virtualisierung
  - docker
---

## Erklären Sie den Unterschied zwischen einem Container (z.B. Docker) und einer klassischen virtuellen Maschine. Welche Vorteile bietet Containerisierung?

=== "Deutsch"
    - **Unterschied:** Ein **Container** isoliert Anwendungen auf Betriebssystemebene und teilt sich den **Host-Kernel**. Eine **VM** virtualisiert über einen **Hypervisor** die Hardware und benötigt je Instanz ein eigenes **Gast-Betriebssystem (Gast-OS)** samt eigenem Kernel.
    - **Vorteile:** geringerer **Ressourcenverbrauch (Overhead)**, **schnellere Startzeiten**, hohe **Portabilität** (einheitliches Image über Umgebungen hinweg) und einfachere **Skalierbarkeit**.

=== "Русский"
    - **Различие:** **Контейнер** изолирует приложения на уровне ОС и использует общий **Host-Kernel**. **VM** через **Hypervisor** виртуализирует оборудование и требует для каждого экземпляра собственную **гостевую ОС (Gast-OS)** с отдельным ядром.
    - **Преимущества:** меньшее **потребление ресурсов (Overhead)**, **быстрый старт**, высокая **портативность** (единый образ для разных сред) и более простое **масштабирование**.
