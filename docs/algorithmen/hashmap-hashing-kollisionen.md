---
tags:
  - ap1
  - algorithmen
  - datenstrukturen
  - hashmap
  - hashing
---

## Was ist eine HashMap? Erklären Sie das Prinzip des Hashings und wie Kollisionen behandelt werden können.

=== "Deutsch"
    Eine **HashMap** speichert eindeutige Schlüssel-Wert-Paare (*Key-Value-Pairs*) und ermöglicht im Mittel Zugriff, Einfügen und Löschen in $O(1)$ (im Worst Case $O(n)$).

    - **Hashing-Prinzip:** Eine deterministische Hashfunktion bildet den Schlüssel auf einen ganzzahligen Hashwert ab; `hash(key) mod m` bestimmt den Bucket-Index im zugrunde liegenden Array der Größe $m$.
    - **Kollisionsbehandlung** (zwei verschiedene Schlüssel treffen denselben Index):
      - **Separate Chaining (Verkettung):** Jeder Bucket speichert eine verkettete Liste (oder ab einer Schwelle einen balancierten Baum) aller kollidierenden Einträge.
      - **Open Addressing (offene Adressierung):** Alle Einträge liegen direkt im Array; bei Belegung wird nach einem festen Schema (z. B. *Linear Probing*) der nächste freie Platz gesucht.

=== "Русский"
    **HashMap** хранит уникальные пары «ключ — значение» (*Key-Value-Pairs*) и в среднем обеспечивает чтение, вставку и удаление за $O(1)$ (в худшем случае $O(n)$).

    - **Принцип хеширования:** детерминированная хеш-функция переводит ключ в целое число (*Hashwert*); выражение `hash(key) mod m` определяет индекс корзины (*Bucket*) в массиве размера $m$.
    - **Обработка коллизий** (два разных ключа дают один индекс):
      - **Separate Chaining (метод цепочек):** каждая корзина хранит связный список (или при превышении порога сбалансированное дерево) всех совпавших элементов.
      - **Open Addressing (открытая адресация):** все элементы хранятся прямо в массиве; при занятой ячейке по заданному правилу (например, *Linear Probing*) ищется следующая свободная.
