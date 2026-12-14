---
tags:
  - ap1
  - softwareentwicklung
  - virtualisierung
  - container
  - docker
---

## Erklären Sie den Unterschied zwischen einem Container (z.B. Docker) und einer klassischen virtuellen Maschine. Welche Vorteile bietet Containerisierung?

=== "Deutsch"
    Ein **Container** nutzt über eine Container-Engine den **Kernel des Host-Betriebssystems** mit und kapselt nur Anwendung samt Abhängigkeiten. Eine **VM** virtualisiert Hardware über einen **Hypervisor** und benötigt jeweils ein eigenes **Gastbetriebssystem**.

    Vorteile: geringer Speicher- und Ressourcenbedarf, schnelle Startzeiten, hohe **Portabilität** über Umgebungen hinweg sowie einfache Skalierung und höhere Dichte pro Host.

=== "Русский"
    **Контейнер** через Container-Engine использует общее **ядро ОС хоста** и изолирует только приложение с зависимостями. **VM** виртуализирует железо через **гипервизор** и требует отдельную **гостевую ОС** для каждой машины.

    Преимущества: малый расход диска и ресурсов, быстрый запуск, высокая **переносимость** между средами, простое масштабирование и большая плотность на одном хосте.
