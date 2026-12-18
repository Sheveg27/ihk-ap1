<!-- card -->
topic: netzwerk
slug: vlan-access-trunk
tags: [ap1, netzwerk, vlan, 802-1q]

## Erklären Sie das VLAN-Konzept. Was ist der Unterschied zwischen einem Access-Port und einem Trunk-Port? Welches Protokoll wird für VLAN-Tagging verwendet?

### DE
Ein **VLAN** (Virtual Local Area Network) teilt ein physisches Layer-2-Netzwerk
logisch in mehrere getrennte Broadcast-Domänen auf. Broadcasts verlassen ihr
eigenes VLAN nicht; Kommunikation zwischen VLANs (z. B. `VLAN 10` und `VLAN 20`)
erfolgt über eine Layer-3-Instanz wie einen Router mit Sub-Interfaces
(`G0/0.10`, `G0/0.20`) oder einen Layer-3-Switch.

- **Access-Port:** genau ein Daten-VLAN (optional zusätzlich ein Voice-VLAN),
  Endgeräte als Gegenstelle, Frames auf der Leitung immer **untagged**. Eingehende
  Frames werden dem Access-VLAN zugeordnet; ausgehend wird ein internes Tag
  entfernt.
- **Trunk-Port:** mehrere VLANs über eine physische Leitung (Switch, Router,
  Firewall, Hypervisor). Frames werden mit 802.1Q **tagged** übertragen; Ausnahme
  ist das konfigurierte **Native VLAN** (Standard: VLAN 1), das untagged läuft.

Standardprotokoll für VLAN-Tagging ist **IEEE 802.1Q**. Es fügt einen
**4 Byte (32 Bit)** langen Header zwischen *Source MAC Address* und
*EtherType/Length* ein (maximale Standard-Frame-Größe steigt von 1518 auf
**1522 Byte**): TPID (16 Bit, `0x8100`), PCP (3 Bit, Priorisierung nach 802.1p),
DEI (1 Bit, Drop Eligible Indicator) und VID (12 Bit, nutzbar `1` bis `4094`;
`0` und `4095` sind reserviert).

### RU
**VLAN** (Virtual Local Area Network) логически делит физическую сеть Layer 2
на отдельные широковещательные домены. Broadcast-трафик не покидает своё VLAN;
маршрутизация между VLAN (например, `VLAN 10` и `VLAN 20`) выполняется на уровне
Layer 3 через маршрутизатор с подинтерфейсами (`G0/0.10`, `G0/0.20`) или
Layer-3-коммутатор.

- **Access-Port:** одно VLAN данных (опционально плюс Voice-VLAN), подключение
  конечных устройств, кадры на линии всегда **untagged**. Входящий кадр получает
  VLAN порта; перед отправкой наружу внутренний тег снимается.
- **Trunk-Port:** несколько VLAN по одному физическому каналу (коммутаторы,
  маршрутизаторы, межсетевые экраны, гипервизоры). Кадры передаются **tagged**
  по 802.1Q, кроме настроенного **Native VLAN** (по умолчанию VLAN 1), которое
  идёт без тега.

Стандарт тегирования — **IEEE 802.1Q**. Заголовок длиной **4 байта (32 бита)**
вставляется между *Source MAC Address* и *EtherType/Length* (максимальный размер
стандартного кадра растёт с 1518 до **1522 байт**): TPID (16 бит, `0x8100`), PCP
(3 бита, приоритеты 802.1p), DEI (1 бит, пометка на сброс при перегрузке) и VID
(12 бит, рабочие значения `1–4094`; `0` и `4095` зарезервированы).

<!-- card -->
topic: algorithmen
slug: big-o-zeitkomplexitaet
tags: [ap1, algorithmen, big-o, zeitkomplexitaet]

## Erklären Sie die O-Notation (Big-O) für die Zeitkomplexität. Ordnen Sie die Komplexitäten O(1), O(log n), O(n), O(n log n), O(n²) nach Effizienz.

### DE
Die **O-Notation (Big-O)** beschreibt die asymptotische obere Schranke für das
Wachstum der Laufzeit eines Algorithmus (meist im *Worst Case*) in Abhängigkeit
von der Eingabegröße $n$ für $n \to \infty$. Konstante Faktoren und Terme
niedrigerer Ordnung entfallen (z. B. wird $3n^2 + 5n + 10$ zu $O(n^2)$).

Reihenfolge von effizient (langsames Wachstum) bis ineffizient (schnelles
Wachstum):

1. $O(1)$ — konstanter Zugriff (z. B. Array-Index)
2. $O(\log n)$ — logarithmisch (z. B. binäre Suche)
3. $O(n)$ — linear (z. B. Maximumsuche im Array)
4. $O(n \log n)$ — linearithmisch (z. B. Merge Sort, Timsort)
5. $O(n^2)$ — quadratisch (z. B. Bubble Sort im Average/Worst Case)

### RU
**O-нотация (Big-O)** задаёт асимптотическую верхнюю границу роста времени
выполнения алгоритма (обычно в худшем случае — *Worst Case*) в зависимости от
размера входа $n$ при $n \to \infty$. Константные множители и младшие слагаемые
отбрасываются (например, $3n^2 + 5n + 10$ записывается как $O(n^2)$).

Порядок от наиболее эффективной к наименее эффективной:

1. $O(1)$ — константное время (доступ по индексу массива)
2. $O(\log n)$ — логарифмическое (бинарный поиск)
3. $O(n)$ — линейное (поиск максимума за один проход)
4. $O(n \log n)$ — линейно-логарифмическое (Merge Sort, Timsort)
5. $O(n^2)$ — квадратичное (Bubble Sort в среднем и худшем случае)

<!-- card -->
topic: algorithmen
slug: bubble-vs-merge-sort
tags: [ap1, algorithmen, sortierung, zeitkomplexitaet]

## Erklären Sie Prinzip und Zeitkomplexität von Bubble Sort und Merge Sort.

### DE
**Bubble Sort** vergleicht wiederholt benachbarte Elemente und tauscht sie bei
falscher Reihenfolge, bis ein Durchlauf ohne Tausch bleibt. Die Zeitkomplexität
liegt im Average und Worst Case bei $O(n^2)$ (Best Case mit Abbruchbedingung:
$O(n)$); zusätzlicher Speicherbedarf: $O(1)$ (*in-place*).

**Merge Sort** teilt die Liste rekursiv in zwei Hälften bis zur Länge 1 und
führt die sortierten Teillisten anschließend geordnet zusammen (*Divide and
Conquer*). Die Zeitkomplexität beträgt im Best, Average und Worst Case
$O(n \log n)$; klassische Array-Implementierungen benötigen $O(n)$ zusätzlichen
Speicher.

### RU
**Bubble Sort** многократно сравнивает соседние элементы и меняет их местами
при неверном порядке, пока проход не завершится без перестановок. Сложность в
среднем и худшем случае — $O(n^2)$ (в лучшем с флагом раннего выхода —
$O(n)$), дополнительная память — $O(1)$ (*in-place*).

**Merge Sort** рекурсивно делит список на две половины до подсписков длиной 1 и
сливает отсортированные части (*Divide and Conquer*). Сложность во всех случаях
(лучшем, среднем и худшем) — $O(n \log n)$; классической реализации на массивах
требуется $O(n)$ дополнительной памяти.

<!-- card -->
topic: wirtschaft
slug: dsgvo-grundsaetze-verantwortlicher-auftragsverarbeiter
tags: [ap1, wirtschaft, dsgvo, datenschutz]

## Nennen Sie fünf wichtige Grundsätze der DSGVO und erklären Sie den Unterschied zwischen dem Verantwortlichen und dem Auftragsverarbeiter.

### DE
1. **Rechtmäßigkeit, Treu und Glauben, Transparenz** (Art. 5 Abs. 1 lit. a): gültige Rechtsgrundlage und nachvollziehbare Verarbeitung.
2. **Zweckbindung** (Art. 5 Abs. 1 lit. b): Erhebung nur für festgelegte, legitime Zwecke; keine unvereinbare Weiterverarbeitung.
3. **Datenminimierung** (Art. 5 Abs. 1 lit. c): Beschränkung auf das für den Zweck notwendige Maß.
4. **Richtigkeit** (Art. 5 Abs. 1 lit. d): sachlich richtige, aktuelle Daten; unverzügliche Berichtigung oder Löschung bei Fehlern.
5. **Speicherbegrenzung** (Art. 5 Abs. 1 lit. e): identifizierbare Speicherung nur solange für den Zweck erforderlich.

Der **Verantwortliche** (Art. 4 Nr. 7 DSGVO) entscheidet über Zwecke und Mittel der Verarbeitung. Der **Auftragsverarbeiter** (Art. 4 Nr. 8, Art. 28 DSGVO) ist eine getrennte Stelle, die Daten ohne eigene Zwecke weisungsgebunden im Auftrag und auf Vertragsbasis verarbeitet.

### RU
1. **Законность, добросовестность, прозрачность** (Art. 5 Abs. 1 lit. a): действительное правовое основание и понятная обработка.
2. **Ограничение цели** (Art. 5 Abs. 1 lit. b): сбор только для определённых законных целей без несовместимой дальнейшей обработки.
3. **Минимизация данных** (Art. 5 Abs. 1 lit. c): ограничение объёмом, необходимым для цели.
4. **Точность** (Art. 5 Abs. 1 lit. d): верные и актуальные данные; немедленное исправление или удаление ошибок.
5. **Ограничение срока хранения** (Art. 5 Abs. 1 lit. e): идентифицируемое хранение лишь пока необходимо для цели.

**Verantwortlicher** (Art. 4 Nr. 7 DSGVO) определяет цели и средства обработки. **Auftragsverarbeiter** (Art. 4 Nr. 8, Art. 28 DSGVO) — отдельная инстанция, обрабатывающая данные без собственных целей по указаниям, поручению и договору.

<!-- card -->
topic: softwareentwicklung
slug: container-vs-vm
tags: [ap1, softwareentwicklung, virtualisierung, container, docker]

## Erklären Sie den Unterschied zwischen einem Container (z.B. Docker) und einer klassischen virtuellen Maschine. Welche Vorteile bietet Containerisierung?

### DE
Ein **Container** nutzt über eine Container-Engine den **Kernel des Host-Betriebssystems** mit und kapselt nur Anwendung samt Abhängigkeiten. Eine **VM** virtualisiert Hardware über einen **Hypervisor** und benötigt jeweils ein eigenes **Gastbetriebssystem**.

Vorteile: geringer Speicher- und Ressourcenbedarf, schnelle Startzeiten, hohe **Portabilität** über Umgebungen hinweg sowie einfache Skalierung und höhere Dichte pro Host.

### RU
**Контейнер** через Container-Engine использует общее **ядро ОС хоста** и изолирует только приложение с зависимостями. **VM** виртуализирует железо через **гипервизор** и требует отдельную **гостевую ОС** для каждой машины.

Преимущества: малый расход диска и ресурсов, быстрый запуск, высокая **переносимость** между средами, простое масштабирование и большая плотность на одном хосте.

<!-- card -->
topic: softwareentwicklung
slug: backup-3-2-1-und-backup-arten
tags: [ap1, softwareentwicklung, backup, datensicherung]

## Erklären Sie die 3-2-1-Backup-Strategie und den Unterschied zwischen Vollbackup, differentiellem und inkrementellem Backup.

### DE
**3-2-1-Regel:** **3** Datenkopien (Original + 2 Backups) auf **2** unterschiedlichen Speichermedien, davon **1** Kopie extern (räumlich getrennt).

- **Vollbackup:** sichert alle Daten vollständig und setzt das Archivbit zurück; Restore aus diesem Backup.
- **Differentielles Backup:** sichert Änderungen seit dem **letzten Vollbackup**, Archivbit bleibt gesetzt; Restore: letztes Vollbackup + letztes differentielles Backup.
- **Inkrementelles Backup:** sichert Änderungen seit dem **letzten beliebigen Backup**, Archivbit wird zurückgesetzt; Restore: letztes Vollbackup + alle folgenden inkrementellen Backups.

### RU
**Правило 3-2-1:** **3** копии данных (оригинал + 2 бэкапа) на **2** разных типах носителей, из них **1** копия внешняя (территориально отдельно).

- **Vollbackup:** сохраняет все данные целиком и сбрасывает архивный бит; восстановление из этой копии.
- **Differentielles Backup:** сохраняет изменения с **последнего Vollbackup**, архивный бит остаётся; восстановление: последнее Vollbackup + последнее дифференциальное.
- **Inkrementelles Backup:** сохраняет изменения с **последнего любого бэкапа**, архивный бит сбрасывается; восстановление: последнее Vollbackup + все последующие инкрементальные.

<!-- card -->
topic: softwareentwicklung
slug: raid-1-5-10-kapazitaet
tags: [ap1, softwareentwicklung, raid, speicher]

## Was versteht man unter RAID 1, RAID 5 und RAID 10? Berechnen Sie die nutzbare Kapazität bei 4 Festplatten à 2 TB für jedes RAID-Level.

### DE
RAID erhöht die **Ausfallsicherheit** (kein Backup). Bei $n = 4$ Festplatten à $C = 2\text{ TB}$:
- **RAID 1 (Mirroring):** identische Spiegelung der Daten; nutzbar $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (Ausfallschutz: 1 Platte pro Spiegelpaar).
- **RAID 5 (Striping mit verteilter Parität):** Datenblöcke und Paritätsinformationen über alle Laufwerke verteilt (ab 3 Platten); nutzbar $(n - 1) \cdot C = 3 \cdot 2\text{ TB} = 6\text{ TB}$ (Ausfallschutz: 1 Platte).
- **RAID 10 (RAID 1 + 0):** Striping über gespiegelte Paare (ab 4 Platten); nutzbar $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (Ausfallschutz: 1 Platte pro Spiegelpaar).

### RU
RAID повышает **отказоустойчивость** (не заменяет бэкап). При $n = 4$ дисках по $C = 2\text{ TB}$:
- **RAID 1 (зеркалирование):** идентичная копия данных; полезно $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (отказ 1 диска в зеркальной паре).
- **RAID 5 (чередование с распределённой чётностью):** блоки данных и чётность распределены по всем дискам (от 3 дисков); полезно $(n - 1) \cdot C = 3 \cdot 2\text{ TB} = 6\text{ TB}$ (отказ 1 диска).
- **RAID 10 (RAID 1 + 0):** чередование поверх зеркальных пар (от 4 дисков); полезно $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (отказ 1 диска в каждой зеркальной паре).

<!-- card -->
topic: netzwerk
slug: nat-pat-ipv4
tags: [ap1, netzwerk, ipv4, nat, pat]

## Erklären Sie NAT und PAT. Warum ist NAT im IPv4-Internet unverzichtbar geworden?

### DE
- **NAT (Network Address Translation):** Ein Router übersetzt IP-Adressen im Paketheader (meist private Adressen nach RFC 1918 in öffentliche IP-Adressen und umgekehrt) anhand einer Übersetzungstabelle.
- **PAT (Port Address Translation / NAPT):** Erweiterung von NAT (m:1), die zusätzlich **TCP-/UDP-Portnummern** umschreibt, sodass viele interne Hosts gleichzeitig eine einzige öffentliche IPv4-Adresse teilen.
- **Unverzichtbarkeit:** Der 32-Bit-IPv4-Adressraum ($2^{32} \approx 4{,}3\text{ Mrd.}$ Adressen) ist erschöpft; NAT/PAT spart öffentliche IPv4-Adressen und verbirgt die interne Netzstruktur nach außen (kein Ersatz für eine Firewall).

### RU
- **NAT (Network Address Translation):** маршрутизатор подменяет IP-адреса в заголовке пакета (обычно частные адреса RFC 1918 на публичные и обратно) по таблице трансляции.
- **PAT (Port Address Translation / NAPT):** расширение NAT (m:1), дополнительно подменяющее **порты TCP/UDP**, благодаря чему множество внутренних хостов одновременно используют один публичный IPv4-адрес.
- **Незаменимость:** 32-битное пространство IPv4 ($2^{32} \approx 4{,}3\text{ млрд}$ адресов) исчерпано; NAT/PAT экономит публичные адреса и скрывает внутреннюю структуру сети (не заменяя межсетевой экран).

<!-- card -->
topic: netzwerk
slug: social-engineering-methoden-gegenmassnahmen
tags: [ap1, netzwerk, it-sicherheit, social-engineering]

## Was ist Social Engineering? Beschreiben Sie drei typische Angriffsmethoden und geeignete Gegenmaßnahmen.

### DE
**Social Engineering** ist die gezielte psychologische Manipulation von Menschen (z. B. durch Vertrauen, Autorität oder Zeitdruck), um vertrauliche Informationen oder Systemzugänge zu erlangen.

- **Phishing:** gefälschte Nachrichten zur Abfrage von Zugangsdaten oder Verbreitung schädlicher Links/Anhänge. *Gegenmaßnahme:* Anti-Phishing-Filter, URL-Prüfung, MFA und Mitarbeiterschulungen.
- **Pretexting / CEO-Fraud:** vorgetäuschte Identität oder Notlage (z. B. angeblicher Vorgesetzter oder IT-Support) zur Freigabe von Daten oder Zahlungen. *Gegenmaßnahme:* Rückruf über unabhängig verifizierte Kontaktdaten und Vier-Augen-Prinzip.
- **Tailgating / Piggybacking:** unbefugtes Betreten gesicherter Bereiche durch dichtes Folgen hinter berechtigten Personen. *Gegenmaßnahme:* Zutrittskontrolle (Badge/Vereinzelung), Besucherpflicht und konsequentes Nachfragen.

### RU
**Social Engineering** — целенаправленное психологическое манипулирование людьми (через доверие, авторитет или срочность) для получения конфиденциальных данных или доступа к системам.

- **Phishing:** поддельные сообщения для кражи учётных данных или перехода по вредоносным ссылкам/вложениям. *Контрмера:* Anti-Phishing-фильтры, проверка URL, MFA и обучение персонала.
- **Pretexting / CEO-Fraud:** вымышленная роль или срочная ситуация (например, мнимый руководитель или ИТ-поддержка) для выманивания данных или платежей. *Контрмера:* обратный звонок по независимо проверенному контакту и правило четырёх глаз.
- **Tailgating / Piggybacking:** проход в защищённую зону следом за сотрудником с доступом. *Контрмера:* контроль доступа (пропуск/шлюз), регистрация гостей и обязательная проверка полномочий.

<!-- card -->
topic: netzwerk
slug: firewall-paketfilter-stateful-application
tags: [ap1, netzwerk, it-sicherheit, firewall]

## Erklären Sie den Unterschied zwischen einer Paketfilter-Firewall, einer Stateful-Inspection-Firewall und einer Application-Layer-Firewall.

### DE
- **Paketfilter-Firewall (stateless, OSI-Schicht 3/4):** prüft jedes Paket isoliert anhand von Header-Daten (Quell-/Ziel-IP, Protokoll, TCP-/UDP-Port) gegen statische Regeln, ohne Verbindungszustand zu kennen.
- **Stateful-Inspection-Firewall (OSI-Schicht 3/4):** führt zusätzlich eine Zustandstabelle (*State Table*) aktiver Verbindungen (z. B. TCP-Handshake) und lässt Antwortpakete nur für gültige bestehende Sitzungen passieren.
- **Application-Layer-Firewall (Proxy / ALG, OSI-Schicht 7):** terminiert die Verbindung als Stellvertreter und prüft neben Header und Zustand auch die Nutzdaten (*Payload*) konkreter Anwendungsprotokolle (z. B. HTTP, DNS, SMTP).

### RU
- **Paketfilter-Firewall (stateless, уровни OSI 3/4):** проверяет каждый пакет изолированно по заголовку (IP источника/назначения, протокол, порт TCP/UDP) и статическим правилам без учёта состояния соединения.
- **Stateful-Inspection-Firewall (уровни OSI 3/4):** дополнительно ведёт таблицу состояний (*State Table*) активных соединений (например, TCP-Handshake) и пропускает ответные пакеты только для действующих сессий.
- **Application-Layer-Firewall (Proxy / ALG, уровень OSI 7):** терминирует соединение как посредник и проверяет помимо заголовков и состояния полезную нагрузку (*Payload*) прикладных протоколов (например, HTTP, DNS, SMTP).

<!-- card -->
topic: softwareentwicklung
slug: compiler-vs-interpreter
tags: [ap1, softwareentwicklung, programmierung, compiler, interpreter]

## Erläutern Sie den Unterschied zwischen einem Compiler und einem Interpreter. Nennen Sie jeweils zwei Programmiersprachen als Beispiel.

### DE
- **Compiler:** übersetzt den gesamten Quellcode **vor der Ausführung** in Maschinencode und erzeugt eine ausführbare Datei; Fehler fallen beim Kompilieren auf, die Ausführung ist schnell. Beispiele: **C**, **C++**.
- **Interpreter:** übersetzt und führt den Quellcode **schrittweise zur Laufzeit** ohne eigene ausführbare Datei aus; plattformabhängig nur über den jeweiligen Interpreter, aber meist langsamer. Beispiele: **Python**, **JavaScript**.

### RU
- **Compiler:** переводит весь исходный код **до запуска** в машинный код и создаёт исполняемый файл; ошибки выявляются при компиляции, выполнение быстрое. Примеры: **C**, **C++**.
- **Interpreter:** переводит и выполняет исходный код **пошагово во время работы** без отдельного исполняемого файла; зависит только от наличия интерпретатора на платформе, но обычно медленнее. Примеры: **Python**, **JavaScript**.

<!-- card -->
topic: datenbanken
slug: acid-eigenschaften-transaktionen
tags: [ap1, datenbanken, sql, transaktionen, acid]

## Erklären Sie die ACID-Eigenschaften einer Datenbanktransaktion und warum sie wichtig sind.

### DE
- **Atomicity (Atomarität):** Eine Transaktion wird vollständig oder gar nicht ausgeführt (*Alles-oder-nichts-Prinzip*); bei Fehlern erfolgt ein `ROLLBACK`.
- **Consistency (Konsistenz):** Die Datenbank wechselt nur von einem gültigen Zustand in den nächsten und hält alle Integritätsregeln (z. B. Constraints, Fremdschlüssel) ein.
- **Isolation:** Gleichzeitige Transaktionen beeinflussen sich nicht gegenseitig (Schutz vor z. B. *Dirty Reads*, *Lost Updates* und *Race Conditions*).
- **Durability (Dauerhaftigkeit):** Nach einem `COMMIT` bleiben Änderungen auch bei Stromausfall oder Systemabsturz dauerhaft gespeichert (z. B. über Transaktionslogs / WAL).

**Bedeutung:** ACID verhindert inkonsistente Datenbestände, Teilbuchungen und Datenverlust bei Parallelzugriffen sowie Systemabstürzen.

### RU
- **Atomicity (атомарность):** транзакция выполняется полностью либо не выполняется вовсе (принцип «всё или ничего»); при ошибке выполняется `ROLLBACK`.
- **Consistency (согласованность):** база данных переходит только из одного допустимого состояния в другое с соблюдением всех правил целостности (например, Constraints, внешние ключи).
- **Isolation (изолированность):** параллельные транзакции не мешают друг другу (защита от *Dirty Reads*, *Lost Updates* и *Race Conditions*).
- **Durability (долговечность):** после `COMMIT` изменения сохраняются даже при отключении питания или сбое системы (например, через журналы транзакций / WAL).

**Значение:** ACID предотвращает несогласованность данных, частичное выполнение операций и потерю подтверждённых записей при параллельной работе и сбоях.

<!-- card -->
topic: netzwerk
slug: mfa-faktorkategorien
tags: [ap1, netzwerk, it-sicherheit, authentifizierung, mfa]

## Was bedeutet Multi-Faktor-Authentifizierung (MFA)? Nennen Sie die drei Faktorkategorien und erklären Sie, warum ein Passwort allein nicht ausreicht.

### DE
**MFA** kombiniert mindestens zwei Authentifizierungsfaktoren aus **unterschiedlichen Kategorien**:
1. **Wissen** (etwas, das man weiß): Passwort, PIN.
2. **Besitz** (etwas, das man hat): Smartphone-App (TOTP/Push), Hardware-Token, Smartcard.
3. **Inhärenz / Biometrie** (etwas, das man ist): Fingerabdruck, Gesichts- oder Iris-Scan.

Ein Passwort allein deckt nur **Wissen** ab und kann durch Phishing, Brute-Force oder Datenlecks (Credential Stuffing) kompromittiert werden; ein zweiter Faktor verhindert den Zugriff trotz bekanntem Passwort.

### RU
**MFA** объединяет минимум два фактора аутентификации из **разных категорий**:
1. **Знание** (*Wissen* — то, что известно): пароль, PIN.
2. **Владение** (*Besitz* — то, чем владеют): приложение на смартфоне (TOTP/Push), аппаратный токен, смарт-карта.
3. **Неотъемлемый признак / биометрия** (*Inhärenz* — то, чем являются): отпечаток пальца, скан лица или радужки.

Один пароль покрывает только категорию **знания** и может быть скомпрометирован через фишинг, перебор или утечки (Credential Stuffing); второй фактор блокирует вход даже при раскрытом пароле.

<!-- card -->
topic: softwareentwicklung
slug: kanban-vs-scrum-kernprinzipien
tags: [ap1, softwareentwicklung, agil, kanban, scrum]

## Was ist Kanban und wie unterscheidet es sich von Scrum? Beschreiben Sie die Kernprinzipien von Kanban.

### DE
**Kanban** ist eine agile Methode zur Steuerung eines **kontinuierlichen Arbeitsflusses** ohne feste Timeboxes oder vorgeschriebene Rollen. **Scrum** arbeitet dagegen iterativ in festen **Sprints** (meist 1–4 Wochen) mit definierten Rollen (*Product Owner*, *Scrum Master*, *Developers*) und Ereignissen (*Sprint Planning*, *Daily Scrum*, *Sprint Review*, *Sprint Retrospective*).

Kernprinzipien (Praktiken) von Kanban:
- **Arbeit visualisieren:** Status aller Aufgaben auf einem Kanban-Board (z. B. *To Do*, *In Progress*, *Done*).
- **WIP begrenzen (*Work in Progress*):** Obergrenze paralleler Aufgaben pro Spalte zur Vermeidung von Engpässen.
- **Flow steuern und Pull-Prinzip:** Neue Aufgaben erst nachziehen, wenn Kapazität frei wird; Durchlaufzeiten messen.
- **Prozessregeln explizit machen** und **Feedbackschleifen** zur kontinuierlichen Verbesserung (*Kaizen*) nutzen.

### RU
**Kanban** — гибкий метод управления **непрерывным потоком работы** без фиксированных таймбоксов и обязательных ролей. **Scrum**, напротив, работает итеративно фиксированными **спринтами** (обычно 1–4 недели) с заданными ролями (*Product Owner*, *Scrum Master*, *Developers*) и событиями (*Sprint Planning*, *Daily Scrum*, *Sprint Review*, *Sprint Retrospective*).

Ключевые принципы (практики) Kanban:
- **Визуализация работы:** отображение статуса задач на доске (например, *To Do*, *In Progress*, *Done*).
- **Ограничение WIP (*Work in Progress*):** лимит одновременных задач в колонке для предотвращения узких мест.
- **Управление потоком и Pull-принцип:** новая задача берётся только при освобождении ёмкости; измеряется время прохождения.
- **Явные правила процесса** и **циклы обратной связи** для непрерывного улучшения (*Kaizen*).

<!-- card -->
topic: netzwerk
slug: tcp-udp-ports-und-udp-vs-tcp
tags: [ap1, netzwerk, tcp, udp, ports]

## Nennen Sie fünf wichtige TCP- und UDP-Portnummern mit dem zugehörigen Dienst. Wann wird UDP statt TCP bevorzugt?

### DE
- **22 / TCP:** SSH (verschlüsselter Fernzugriff)
- **53 / UDP (und TCP):** DNS (Namensauflösung; TCP u. a. bei Zonentransfer und großen Antworten)
- **67, 68 / UDP:** DHCP (automatische IP-Konfiguration: Server `67`, Client `68`)
- **80 / TCP:** HTTP (unverschlüsselte Webübertragung)
- **443 / TCP (und UDP):** HTTPS (TLS-verschlüsselte Webübertragung; UDP bei HTTP/3 bzw. QUIC)

**UDP statt TCP:** UDP arbeitet **verbindungslos** ohne 3-Way-Handshake, Empfangsbestätigung und Retransmission. Es wird bevorzugt, wenn **geringe Latenz** und geringer Overhead wichtiger sind als einzelne Paketverluste (z. B. VoIP, Live-Streaming, Online-Spiele, DNS).

### RU
- **22 / TCP:** SSH (шифрованный удалённый доступ)
- **53 / UDP (и TCP):** DNS (разрешение имён; TCP в т. ч. при передаче зон и крупных ответах)
- **67, 68 / UDP:** DHCP (автоматическая выдача IP-конфигурации: сервер `67`, клиент `68`)
- **80 / TCP:** HTTP (нешифрованная передача веб-данных)
- **443 / TCP (и UDP):** HTTPS (передача веб-данных с TLS; UDP для HTTP/3 / QUIC)

**UDP вместо TCP:** UDP работает **без установления соединения**, без 3-Way-Handshake, подтверждений доставки и повторной отправки. Его выбирают, когда **низкая задержка** и малые накладные расходы важнее потери отдельных пакетов (например, VoIP, стриминг, онлайн-игры, DNS).

<!-- card -->
topic: softwareentwicklung
slug: wasserfall-vs-scrum
tags: [ap1, softwareentwicklung, projektmanagement, wasserfall, scrum]

## Vergleichen Sie das Wasserfallmodell und Scrum. Nennen Sie jeweils Vor- und Nachteile und wann welches Modell geeignet ist.

### DE
- **Wasserfallmodell (sequenziell):** Phasen (*Analyse, Entwurf, Implementierung, Test, Betrieb*) laufen nacheinander ab. *Vorteile:* klare Meilensteine, gute Planbarkeit von Budget, Terminen und Dokumentation. *Nachteile:* unflexibel bei späten Änderungen, Fehler fallen oft erst spät im Test auf. *Geeignet:* stabile, klar definierte Anforderungen und regulierte/standardisierte Projekte.
- **Scrum (iterativ-inkrementell):** Entwicklung in kurzen **Sprints** (1–4 Wochen) mit festen Rollen (*Product Owner*, *Scrum Master*, *Developers*). *Vorteile:* schnelle Anpassung an neue Anforderungen, frühes Kundenfeedback und lauffähige Inkremente. *Nachteile:* schwerer planbare Gesamtkosten/-termine, hoher Abstimmungsaufwand. *Geeignet:* komplexe Projekte mit unklaren oder sich häufig ändernden Anforderungen.

### RU
- **Wasserfallmodell (последовательная модель):** фазы (*анализ, проектирование, реализация, тестирование, эксплуатация*) идут строго друг за другом. *Плюсы:* чёткие вехи, хорошая планируемость бюджета, сроков и документации. *Минусы:* низкая гибкость при поздних правках, ошибки часто выявляются поздно на тестировании. *Подходит:* стабильные, чётко заданные требования и регламентированные/стандартные проекты.
- **Scrum (итеративно-инкрементальная модель):** разработка короткими **спринтами** (1–4 недели) с чёткими ролями (*Product Owner*, *Scrum Master*, *Developers*). *Плюсы:* быстрая адаптация к новым требованиям, ранняя обратная связь заказчика и рабочие инкременты. *Минусы:* сложнее прогнозировать итоговый бюджет и срок, высокие затраты на коммуникацию. *Подходит:* сложные проекты с неясными или часто меняющимися требованиями.

<!-- card -->
topic: datenbanken
slug: sql-ddl-dml-dcl
tags: [ap1, datenbanken, sql, ddl, dml, dcl]

## Erklären Sie den Unterschied zwischen DDL, DML und DCL in SQL und nennen Sie jeweils zwei Befehle.

### DE
- **DDL (Data Definition Language):** definiert, ändert oder löscht die **Datenbankstruktur** (Schema, Tabellen, Indizes). Befehle: `CREATE`, `ALTER` (auch `DROP`).
- **DML (Data Manipulation Language):** fügt **Datensätze** in Tabellen ein, ändert oder löscht sie (`SELECT` wird meist separat als DQL geführt). Befehle: `INSERT`, `DELETE` (auch `UPDATE`).
- **DCL (Data Control Language):** steuert **Zugriffsrechte** von Benutzern und Rollen auf Datenbankobjekte. Befehle: `GRANT`, `REVOKE`.

### RU
- **DDL (Data Definition Language):** определяет, изменяет или удаляет **структуру базы данных** (схему, таблицы, индексы). Команды: `CREATE`, `ALTER` (также `DROP`).
- **DML (Data Manipulation Language):** добавляет, изменяет или удаляет **записи** в таблицах (`SELECT` обычно выделяют отдельно в DQL). Команды: `INSERT`, `DELETE` (также `UPDATE`).
- **DCL (Data Control Language):** управляет **правами доступа** пользователей и ролей к объектам базы данных. Команды: `GRANT`, `REVOKE`.

<!-- card -->
topic: algorithmen
slug: hashmap-hashing-kollisionen
tags: [ap1, algorithmen, datenstrukturen, hashmap, hashing]

## Was ist eine HashMap? Erklären Sie das Prinzip des Hashings und wie Kollisionen behandelt werden können.

### DE
Eine **HashMap** speichert eindeutige Schlüssel-Wert-Paare (*Key-Value-Pairs*) und ermöglicht im Mittel Zugriff, Einfügen und Löschen in $O(1)$ (im Worst Case $O(n)$).

- **Hashing-Prinzip:** Eine deterministische Hashfunktion bildet den Schlüssel auf einen ganzzahligen Hashwert ab; `hash(key) mod m` bestimmt den Bucket-Index im zugrunde liegenden Array der Größe $m$.
- **Kollisionsbehandlung** (zwei verschiedene Schlüssel treffen denselben Index):
  - **Separate Chaining (Verkettung):** Jeder Bucket speichert eine verkettete Liste (oder ab einer Schwelle einen balancierten Baum) aller kollidierenden Einträge.
  - **Open Addressing (offene Adressierung):** Alle Einträge liegen direkt im Array; bei Belegung wird nach einem festen Schema (z. B. *Linear Probing*) der nächste freie Platz gesucht.

### RU
**HashMap** хранит уникальные пары «ключ — значение» (*Key-Value-Pairs*) и в среднем обеспечивает чтение, вставку и удаление за $O(1)$ (в худшем случае $O(n)$).

- **Принцип хеширования:** детерминированная хеш-функция переводит ключ в целое число (*Hashwert*); выражение `hash(key) mod m` определяет индекс корзины (*Bucket*) в массиве размера $m$.
- **Обработка коллизий** (два разных ключа дают один индекс):
  - **Separate Chaining (метод цепочек):** каждая корзина хранит связный список (или при превышении порога сбалансированное дерево) всех совпавших элементов.
  - **Open Addressing (открытая адресация):** все элементы хранятся прямо в массиве; при занятой ячейке по заданному правилу (например, *Linear Probing*) ищется следующая свободная.

<!-- card -->
topic: wirtschaft
slug: earned-value-analyse-projektstand
tags: [ap1, wirtschaft, projektmanagement, eva, kennzahlen]

## Ein IT-Projekt hat ein Budget von 200.000 Euro und soll in 8 Monaten abgeschlossen sein. Nach 4 Monaten sind 120.000 Euro ausgegeben, aber nur 40% der Arbeit erledigt. Bewerten Sie den Projektstand mit der Earned-Value-Analyse.

### DE
Bei linearer Planung ($BAC = 200.000\text{ €}$, Monat 4 von 8):
- $PV = 200.000 \cdot 0{,}50 = 100.000\text{ €}$, $AC = 120.000\text{ €}$, $EV = 200.000 \cdot 0{,}40 = 80.000\text{ €}$.
- **Kosten:** $CV = EV - AC = -40.000\text{ €}$, $CPI = \frac{EV}{AC} \approx 0{,}67$ ($< 1 \Rightarrow$ **Kostenüberschreitung**).
- **Termin:** $SV = EV - PV = -20.000\text{ €}$, $SPI = \frac{EV}{PV} = 0{,}80$ ($< 1 \Rightarrow$ **Terminverzug**).
- **Prognose:** $EAC = \frac{BAC}{CPI} = 300.000\text{ €}$ ($VAC = BAC - EAC = -100.000\text{ €}$). Das Projekt ist kritisch (zu teuer und zu langsam).

### RU
При линейном плане ($BAC = 200.000\text{ €}$, 4-й месяц из 8):
- $PV = 200.000 \cdot 0{,}50 = 100.000\text{ €}$, $AC = 120.000\text{ €}$, $EV = 200.000 \cdot 0{,}40 = 80.000\text{ €}$.
- **Затраты:** $CV = EV - AC = -40.000\text{ €}$, $CPI = \frac{EV}{AC} \approx 0{,}67$ ($< 1 \Rightarrow$ **перерасход**).
- **Сроки:** $SV = EV - PV = -20.000\text{ €}$, $SPI = \frac{EV}{PV} = 0{,}80$ ($< 1 \Rightarrow$ **отставание от графика**).
- **Прогноз:** $EAC = \frac{BAC}{CPI} = 300.000\text{ €}$ ($VAC = BAC - EAC = -100.000\text{ €}$). Статус критический (дороже и медленнее плана).

<!-- card -->
topic: netzwerk
slug: netzwerkdiagnose-cli-tools
tags: [ap1, netzwerk, troubleshooting, cli, dns]

## Ein Mitarbeiter klagt über langsames Internet. Beschreiben Sie systematisch, wie Sie das Netzwerkproblem mit Kommandozeilen-Tools diagnostizieren würden.

### DE
Systematische Prüfung (von lokal nach extern):
1. `ipconfig /all`: IP-Adresse, Subnetzmaske, Standardgateway und DNS-Server prüfen.
2. `ping 127.0.0.1`: lokalen TCP/IP-Stack testen.
3. `ping <Standardgateway>`: LAN-/WLAN-Strecke bis zum Router auf Latenz und Paketverlust prüfen.
4. `ping 8.8.8.8`: externe IP-Erreichbarkeit, Latenz und Paketverlust ohne DNS testen.
5. `nslookup google.com`: DNS-Namensauflösung getrennt prüfen.
6. `tracert 8.8.8.8` (bzw. `pathping 8.8.8.8`): Hop bestimmen, ab dem hohe Latenzen oder Paketverluste auftreten.

### RU
Систематическая проверка (от локального к внешнему):
1. `ipconfig /all`: проверить IP-адрес, маску подсети, основной шлюз и DNS-серверы.
2. `ping 127.0.0.1`: проверить локальный стек TCP/IP.
3. `ping <Standardgateway>`: проверить участок LAN/WLAN до маршрутизатора на задержку и потерю пакетов.
4. `ping 8.8.8.8`: проверить внешнюю IP-доступность, задержку и потерю пакетов без DNS.
5. `nslookup google.com`: отдельно проверить разрешение DNS-имён.
6. `tracert 8.8.8.8` (или `pathping 8.8.8.8`): определить узел маршрута (*Hop*), начиная с которого растут задержка или потери пакетов.

<!-- card -->
topic: algorithmen
slug: binaere-vs-lineare-suche
tags: [ap1, algorithmen, suche, zeitkomplexitaet]

## Was ist der Unterschied zwischen einer binären Suche und einer linearen Suche? Berechnen Sie die maximale Anzahl Vergleiche bei 1024 Elementen.

### DE
- **Lineare Suche:** prüft Elemente nacheinander (auch für unsortierte Daten geeignet); Worst Case $O(n)$.
- **Binäre Suche:** setzt sortierte Daten voraus, vergleicht mit dem mittleren Element und halbiert den Suchbereich je Schritt (*Divide and Conquer*); Worst Case $O(\log n)$.
- **Max. Vergleiche bei $n = 1024$:**
  - Linear: $1024$ Vergleiche.
  - Binär: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ Vergleiche (bei $10$ Halbierungsschritten; $2^{10} = 1024$).

### RU
- **Линейный поиск (Lineare Suche):** проверяет элементы последовательно (подходит и для неотсортированных данных); Worst Case $O(n)$.
- **Бинарный поиск (Binäre Suche):** требует отсортированных данных, сравнивает со средним элементом и вдвое сокращает область поиска на каждом шаге (*Divide and Conquer*); Worst Case $O(\log n)$.
- **Макс. число сравнений при $n = 1024$:**
  - Линейный: $1024$ сравнения.
  - Бинарный: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ сравнений (при $10$ делениях пополам; $2^{10} = 1024$).

<!-- card -->
topic: systemtechnik
slug: container-vs-vm
tags: [ap1, systemtechnik, virtualisierung, docker]

## Erklären Sie den Unterschied zwischen einem Container (z.B. Docker) und einer klassischen virtuellen Maschine. Welche Vorteile bietet Containerisierung?

### DE
- **Unterschied:** Ein **Container** isoliert Anwendungen auf Betriebssystemebene und teilt sich den **Host-Kernel**. Eine **VM** virtualisiert über einen **Hypervisor** die Hardware und benötigt je Instanz ein eigenes **Gast-Betriebssystem (Gast-OS)** samt eigenem Kernel.
- **Vorteile:** geringerer **Ressourcenverbrauch (Overhead)**, **schnellere Startzeiten**, hohe **Portabilität** (einheitliches Image über Umgebungen hinweg) und einfachere **Skalierbarkeit**.

### RU
- **Различие:** **Контейнер** изолирует приложения на уровне ОС и использует общий **Host-Kernel**. **VM** через **Hypervisor** виртуализирует оборудование и требует для каждого экземпляра собственную **гостевую ОС (Gast-OS)** с отдельным ядром.
- **Преимущества:** меньшее **потребление ресурсов (Overhead)**, **быстрый старт**, высокая **портативность** (единый образ для разных сред) и более простое **масштабирование**.

<!-- card -->
topic: bwl
slug: amortisationszeit-kumulationsmethode
tags: [ap1, bwl, wirtschaftlichkeit, amortisation]

## Berechnen Sie die Amortisationszeit: Eine neue Software kostet 60.000 Euro. Die jährlichen Einsparungen betragen 18.000 Euro im ersten Jahr, 22.000 Euro im zweiten Jahr und 25.000 Euro ab dem dritten Jahr.

### DE
**Kumulationsmethode** (ungleichmäßige Einsparungen):
- **Jahr 1:** $18.000\,\text{€}$ (Rest: $60.000 - 18.000 = 42.000\,\text{€}$)
- **Jahr 2:** $18.000 + 22.000 = 40.000\,\text{€}$ (Rest: $60.000 - 40.000 = 20.000\,\text{€}$)
- **Jahr 3 (anteilig):** $\frac{20.000\,\text{€}}{25.000\,\text{€}} = 0{,}8\text{ Jahre} = 0{,}8 \cdot 12 = 9{,}6\text{ Monate}$
- **Amortisationszeit:** **$2{,}8\text{ Jahre}$** (bzw. **$2\text{ Jahre und }9{,}6\text{ Monate}$** / **$33{,}6\text{ Monate}$**, aufgerundet $34\text{ Monate}$).

### RU
**Метод накопления (Kumulationsmethode)** (неравномерная экономия):
- **Год 1:** $18.000\,\text{€}$ (остаток: $60.000 - 18.000 = 42.000\,\text{€}$)
- **Год 2:** $18.000 + 22.000 = 40.000\,\text{€}$ (остаток: $60.000 - 40.000 = 20.000\,\text{€}$)
- **Год 3 (пропорционально):** $\frac{20.000\,\text{€}}{25.000\,\text{€}} = 0{,}8\text{ года} = 0{,}8 \cdot 12 = 9{,}6\text{ мес.}$
- **Срок окупаемости (Amortisationszeit):** **$2{,}8\text{ года}$** (или **$2\text{ года и }9{,}6\text{ мес.}$** / **$33{,}6\text{ мес.}$**, с округлением вверх $34\text{ мес.}$).

<!-- card -->
topic: hardware
slug: uefi-bootvorgang-vs-bios
tags: [ap1, hardware, uefi, bios]

## Beschreiben Sie die vier Hauptphasen des Bootvorgangs eines PCs mit UEFI-Firmware. Welchen Vorteil bietet UEFI gegenüber dem klassischen BIOS?

### DE
**Vier Hauptphasen:**
1. **Einschalten & POST (Firmware-Phase):** UEFI führt den Selbsttest (*Power-On Self-Test*) durch, initialisiert Hardware (CPU, RAM) und lädt Basis-Treiber.
2. **Boot-Manager & Bootloader:** UEFI liest die **EFI-Systempartition (ESP)**, prüft ggf. Signaturen (**Secure Boot**) und startet den OS-Bootloader.
3. **Kernel-Start:** Der Bootloader lädt den **Betriebssystem-Kernel** (samt Treibern) in den RAM und übergibt die Kontrolle.
4. **OS-Start (User Space):** Der Kernel startet Systemdienste sowie Benutzeroberfläche und gibt das System zur Anmeldung frei.

**Vorteile gegenüber BIOS:** **Secure Boot** (Schutz vor manipulierten Bootloadern), **GPT-Unterstützung** (Datenträger > 2 TB statt MBR-Limit), **grafische Oberfläche mit Maussteuerung**, schnellere Bootzeiten sowie native 64-Bit- und Netzwerk-/Treiberunterstützung.

### RU
**Четыре основные фазы:**
1. **Включение и POST (фаза прошивки):** UEFI выполняет самотестирование (*Power-On Self-Test*), инициализирует оборудование (CPU, RAM) и загружает базовые драйверы.
2. **Boot-Manager и Bootloader:** UEFI читает **EFI-Systempartition (ESP)**, при необходимости проверяет подписи (**Secure Boot**) и запускает загрузчик ОС.
3. **Запуск ядра (Kernel-Start):** загрузчик помещает **ядро ОС** (вместе с драйверами) в RAM и передаёт ему управление.
4. **Запуск ОС (User Space):** ядро запускает системные службы и пользовательский интерфейс, после чего открывается вход в систему.

**Преимущества перед BIOS:** **Secure Boot** (защита от подменённых загрузчиков), поддержка **GPT** (диски > 2 TB вместо лимита MBR), **графический интерфейс с управлением мышью**, более быстрая загрузка, нативная 64-битная архитектура и поддержка сети/драйверов до старта ОС.

<!-- card -->
topic: netzwerk
slug: wlan-standards-wifi-5-vs-6
tags: [ap1, netzwerk, wlan, ieee-802-11]

## Welche WLAN-Standards kennen Sie? Vergleichen Sie Wi-Fi 5 und Wi-Fi 6 hinsichtlich Frequenzband, maximaler Datenrate und einer Schlüsseltechnologie.

### DE
- **WLAN-Standards (IEEE 802.11):** **802.11n** (Wi-Fi 4), **802.11ac** (Wi-Fi 5), **802.11ax** (Wi-Fi 6 / 6E), **802.11be** (Wi-Fi 7). *(Älter: a/b/g.)*
- **Vergleich Wi-Fi 5 vs. Wi-Fi 6:**

| Merkmal | Wi-Fi 5 (802.11ac) | Wi-Fi 6 (802.11ax) |
| :--- | :--- | :--- |
| **Frequenzband** | nur $5\text{ GHz}$ | $2{,}4\text{ GHz}$ und $5\text{ GHz}$ *(6E: $+6\text{ GHz}$)* |
| **Max. Datenrate** | bis ca. $6{,}9\text{ Gbit/s}$ | bis ca. $9{,}6\text{ Gbit/s}$ |
| **Schlüsseltechnologie** | **MU-MIMO** (nur Downlink), 256-QAM | **OFDMA**, **BSS Coloring** (weniger Interferenzen), TWT, MU-MIMO (Up-/Downlink), 1024-QAM |

### RU
- **Стандарты WLAN (IEEE 802.11):** **802.11n** (Wi-Fi 4), **802.11ac** (Wi-Fi 5), **802.11ax** (Wi-Fi 6 / 6E), **802.11be** (Wi-Fi 7). *(Устаревшие: a/b/g.)*
- **Сравнение Wi-Fi 5 и Wi-Fi 6:**

| Параметр | Wi-Fi 5 (802.11ac) | Wi-Fi 6 (802.11ax) |
| :--- | :--- | :--- |
| **Частотный диапазон** | только $5\text{ GHz}$ | $2{,}4\text{ GHz}$ и $5\text{ GHz}$ *(6E: $+6\text{ GHz}$)* |
| **Макс. скорость** | до ~ $6{,}9\text{ Gbit/s}$ | до ~ $9{,}6\text{ Gbit/s}$ |
| **Ключевая технология** | **MU-MIMO** (только Downlink), 256-QAM | **OFDMA**, **BSS Coloring** (меньше помех), TWT, MU-MIMO (Up-/Downlink), 1024-QAM |

<!-- card -->
topic: netzwerk
slug: proxy-forward-vs-reverse
tags: [ap1, netzwerk, proxy, it-sicherheit]

## Was ist ein Proxy-Server? Unterscheiden Sie Forward-Proxy und Reverse-Proxy anhand ihrer Funktion und Einsatzzwecke.

### DE
- **Proxy-Server:** vermittelnder Server (*Stellvertreter*), der Anfragen zwischen Client und Zielserver entgegennimmt, prüft, ggf. zwischenspeichert (**Caching**) und stellvertretend weiterleitet.
- **Forward-Proxy:** steht **vor den Clients** und vertritt diese nach außen (verbirgt Client-IPs). **Zwecke:** Anonymität, **Zugriffskontrolle/Content-Filterung**, Caching, Protokollierung.
- **Reverse-Proxy:** steht **vor den Backend-Servern** und vertritt diese nach außen (verbirgt interne Serverstruktur). **Zwecke:** **Load Balancing** (Lastverteilung), **DDoS-/WAF-Schutz**, **TLS-/SSL-Terminierung**, Caching.

### RU
- **Прокси-сервер (Proxy-Server):** сервер-посредник (*Stellvertreter*), который принимает запросы между клиентом и целевым сервером, проверяет их, при необходимости кэширует (**Caching**) и пересылает от своего имени.
- **Forward-Proxy:** стоит **перед клиентами** и представляет их вовне (скрывает IP клиентов). **Цели:** анонимность, **контроль доступа / фильтрация контента**, кэширование, логирование.
- **Reverse-Proxy:** стоит **перед backend-серверами** и представляет их вовне (скрывает внутреннюю структуру серверов). **Цели:** **Load Balancing** (балансировка нагрузки), **защита от DDoS / WAF**, **TLS-/SSL-терминация**, кэширование.

<!-- card -->
topic: hardware
slug: usb-3-2-gen-vergleich
tags: [ap1, hardware, usb, schnittstellen]

## Erklären Sie den Unterschied zwischen USB 3.2 Gen 1, Gen 2 und Gen 2x2. Welche maximalen Datenraten werden jeweils erreicht?

### DE
- **USB 3.2 Gen 1** *(ehem. USB 3.0)*: $1\text{ Lane}$, 8b/10b-Kodierung, max. **$5\text{ Gbit/s}$**.
- **USB 3.2 Gen 2** *(ehem. USB 3.1 Gen 2)*: $1\text{ Lane}$, effizientere 128b/132b-Kodierung, max. **$10\text{ Gbit/s}$**.
- **USB 3.2 Gen 2x2:** **$2\text{ Lanes}$** à $10\text{ Gbit/s}$ (nur mit **USB-C**), max. **$20\text{ Gbit/s}$**.

### RU
- **USB 3.2 Gen 1** *(бывш. USB 3.0)*: $1\text{ Lane}$, кодирование 8b/10b, макс. **$5\text{ Gbit/s}$**.
- **USB 3.2 Gen 2** *(бывш. USB 3.1 Gen 2)*: $1\text{ Lane}$, более эффективное кодирование 128b/132b, макс. **$10\text{ Gbit/s}$**.
- **USB 3.2 Gen 2x2:** **$2\text{ Lanes}$** по $10\text{ Gbit/s}$ (только с **USB-C**), макс. **$20\text{ Gbit/s}$**.

<!-- card -->
topic: it-sicherheit
slug: cia-triade
tags: [ap1, it-sicherheit, cia-triade, schutzziele]

## Erklären Sie die CIA-Triade der Informationssicherheit und geben Sie zu jedem Schutzziel ein konkretes Beispiel aus dem Unternehmensalltag.

### DE
- **Vertraulichkeit (*Confidentiality*):** Daten sind nur für befugte Personen zugänglich (Schutz vor unbefugter Kenntnisnahme). *Beispiel:* Personal- und Gehaltsdaten sind verschlüsselt und nur per **2FA** und Rollenkonzept für die Personalabteilung abrufbar.
- **Integrität (*Integrity*):** Daten bleiben vollständig, korrekt und unverfälscht; Änderungen sind nachvollziehbar. *Beispiel:* Digitale Rechnungen und Überweisungen werden mittels **Prüfsumme (Hash)** oder **digitaler Signatur** gegen Manipulation geschützt.
- **Verfügbarkeit (*Availability*):** IT-Systeme und Daten stehen bei Bedarf zuverlässig bereit. *Beispiel:* **RAID**, **USV** und regelmäßige **Backups** sichern den unterbrechungsfreien Zugriff auf das ERP-System.

### RU
- **Конфиденциальность (*Vertraulichkeit / Confidentiality*):** данные доступны только уполномоченным лицам (защита от несанкционированного доступа). *Пример:* кадровые и зарплатные данные зашифрованы и доступны только отделу кадров по ролевой модели и **2FA**.
- **Целостность (*Integrität / Integrity*):** данные остаются полными, корректными и неизменёнными; изменения отслеживаются. *Пример:* электронные счета и переводы защищаются от подделки с помощью **хеша (Prüfsumme)** или **цифровой подписи**.
- **Доступность (*Verfügbarkeit / Availability*):** ИТ-системы и данные надёжно доступны тогда, когда они нужны. *Пример:* **RAID**, **ИБП (USV)** и регулярные **резервные копии (Backups)** обеспечивают бесперебойную работу ERP-системы.

<!-- card -->
topic: bwl
slug: nutzwertanalyse-server
tags: [ap1, bwl, nutzwertanalyse, beschaffung]

## Führen Sie eine Nutzwertanalyse durch: Server A (Preis: 8, Performance: 9, Support: 6), Server B (Preis: 6, Performance: 7, Support: 9). Gewichtung: Preis 40%, Performance 35%, Support 25%.

### DE
**Prüfung Gewichtung:** $40\,\% + 35\,\% + 25\,\% = 100\,\%$

| Kriterium | Gewichtung | Server A (Punkte) | Server A (gewichtet) | Server B (Punkte) | Server B (gewichtet) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Preis | $0{,}40$ | $8$ | $3{,}20$ | $6$ | $2{,}40$ |
| Performance | $0{,}35$ | $9$ | $3{,}15$ | $7$ | $2{,}45$ |
| Support | $0{,}25$ | $6$ | $1{,}50$ | $9$ | $2{,}25$ |
| **Gesamtnutzwert** | **$1{,}00$** | — | **$7{,}85$** | — | **$7{,}10$** |

**Ergebnis:** **Server A** ist zu wählen, da er den höheren Gesamtnutzwert erreicht ($7{,}85 > 7{,}10$).

### RU
**Проверка весов:** $40\,\% + 35\,\% + 25\,\% = 100\,\%$

| Критерий | Вес | Server A (баллы) | Server A (взвешенно) | Server B (баллы) | Server B (взвешенно) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Цена (Preis) | $0{,}40$ | $8$ | $3{,}20$ | $6$ | $2{,}40$ |
| Производительность (Performance) | $0{,}35$ | $9$ | $3{,}15$ | $7$ | $2{,}45$ |
| Поддержка (Support) | $0{,}25$ | $6$ | $1{,}50$ | $9$ | $2{,}25$ |
| **Итоговая полезность (Gesamtnutzwert)** | **$1{,}00$** | — | **$7{,}85$** | — | **$7{,}10$** |

**Вывод:** следует выбрать **Server A**, так как его итоговая полезность выше ($7{,}85 > 7{,}10$).

<!-- card -->
topic: programmierung
slug: compiler-vs-interpreter
tags: [ap1, programmierung, compiler, interpreter]

## Erläutern Sie den Unterschied zwischen einem Compiler und einem Interpreter. Nennen Sie jeweils zwei Programmiersprachen als Beispiel.

### DE
- **Compiler:** übersetzt den gesamten Quellcode **vor der Ausführung** in eine ausführbare Maschinencode-Datei. Fehler fallen vor dem Start auf; höhere Laufzeitgeschwindigkeit, aber plattformabhängiges Ergebnis. *Beispiele:* **C**, **C++** *(auch Rust, Go)*.
- **Interpreter:** liest, übersetzt und führt den Quellcode **zur Laufzeit** schrittweise (Zeile für Zeile bzw. Anweisung für Anweisung) aus. Fehler treten erst bei Erreichen der Zeile auf; langsamer, aber plattformunabhängig (sofern Interpreter vorhanden). *Beispiele:* **Python**, **JavaScript** *(auch PHP, Ruby)*.

### RU
- **Compiler (компилятор):** переводит весь исходный код **до запуска** в исполняемый файл с машинным кодом. Ошибки выявляются до старта; выше скорость работы, но результат зависит от платформы. *Примеры:* **C**, **C++** *(также Rust, Go)*.
- **Interpreter (интерпретатор):** читает, переводит и выполняет код **во время работы (zur Laufzeit)** пошагово (строка за строкой / инструкция за инструкцией). Ошибки проявляются при достижении строки; медленнее, но не зависит от платформы (при наличии интерпретатора). *Примеры:* **Python**, **JavaScript** *(также PHP, Ruby)*.

<!-- card -->
topic: algorithmen
slug: big-o-notation
tags: [ap1, algorithmen, zeitkomplexitaet, big-o]

## Erklären Sie die O-Notation (Big-O) für die Zeitkomplexität. Ordnen Sie die Komplexitäten O(1), O(log n), O(n), O(n log n), O(n²) nach Effizienz.

### DE
- **Big-O-Notation:** beschreibt die **asymptotische obere Schranke** (meist **Worst Case**) für das Wachstum der Laufzeit bzw. Operationsanzahl eines Algorithmus in Abhängigkeit von der **Eingabegröße $n$** (Konstanten und niedrige Terme entfallen).
- **Reihenfolge (effizienteste → langsamste):**
  $$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2)$$

### RU
- **Нотация Big-O:** описывает **асимптотическую верхнюю границу** (обычно **Worst Case**) роста времени выполнения или числа операций алгоритма в зависимости от **размера входных данных $n$** (константы и младшие члены отбрасываются).
- **Порядок (от самой эффективной к самой медленной):**
  $$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2)$$

<!-- card -->
topic: bwl
slug: tco-total-cost-of-ownership
tags: [ap1, bwl, tco, kostenarten]

## Was versteht man unter TCO (Total Cost of Ownership)? Welche Kostenarten müssen bei der Anschaffung eines neuen Servers berücksichtigt werden?

### DE
- **TCO (Total Cost of Ownership):** umfasst sämtliche **direkten und indirekten Kosten** eines IT-Systems über den gesamten **Lebenszyklus** — von der Anschaffung über den Betrieb bis zur Entsorgung (**CapEx** und **OpEx**).
- **Kostenarten beim Server:**
  - **Anschaffung & Einführung:** Kaufpreis (Hardware), Lizenzen, Lieferung, Installation/Migration, Schulung.
  - **Betrieb:** Strom und Kühlung, Rack-/Raumkosten, Wartung/Support, Updates, Backups, Personal/Administration, ggf. Ausfallkosten.
  - **Stilllegung:** sichere Datenlöschung und fachgerechte Entsorgung.

### RU
- **TCO (совокупная стоимость владения):** включает все **прямые и косвенные затраты** на ИТ-систему за весь **жизненный цикл** — от приобретения и эксплуатации до утилизации (**CapEx** и **OpEx**).
- **Виды затрат для сервера:**
  - **Приобретение и внедрение:** цена покупки (железо), лицензии, доставка, установка/миграция, обучение.
  - **Эксплуатация:** электроэнергия и охлаждение, место в стойке/помещении, обслуживание/поддержка, обновления, резервное копирование, персонал/администрирование, возможные простои.
  - **Вывод из эксплуатации:** безопасное удаление данных и надлежащая утилизация.

<!-- card -->
topic: it-sicherheit
slug: cia-triade2
tags: [ap1, it-sicherheit, cia-triade, schutzziele]

## Erklären Sie die CIA-Triade der Informationssicherheit und geben Sie zu jedem Schutzziel ein konkretes Beispiel aus dem Unternehmensalltag.

### DE
- **Vertraulichkeit (*Confidentiality*):** Daten sind nur für befugte Personen zugänglich (Schutz vor unbefugter Kenntnisnahme). *Beispiel:* Personal- und Gehaltsdaten sind verschlüsselt und nur per **2FA** und Rollenkonzept für die Personalabteilung abrufbar.
- **Integrität (*Integrity*):** Daten bleiben vollständig, korrekt und unverfälscht; Änderungen sind nachvollziehbar. *Beispiel:* Digitale Rechnungen und Überweisungen werden mittels **Prüfsumme (Hash)** oder **digitaler Signatur** gegen Manipulation geschützt.
- **Verfügbarkeit (*Availability*):** IT-Systeme und Daten stehen bei Bedarf zuverlässig bereit. *Beispiel:* **RAID**, **USV** sowie regelmäßige, räumlich getrennte **Backups** sichern den Zugriff auf das ERP-System.

### RU
- **Конфиденциальность (*Vertraulichkeit / Confidentiality*):** данные доступны только уполномоченным лицам (защита от несанкционированного доступа). *Пример:* кадровые и зарплатные данные зашифрованы и доступны только отделу кадров по ролевой модели и **2FA**.
- **Целостность (*Integrität / Integrity*):** данные остаются полными, корректными и неизменёнными; изменения отслеживаются. *Пример:* электронные счета и переводы защищаются от подделки с помощью **хеша (Prüfsumme)** или **цифровой подписи**.
- **Доступность (*Verfügbarkeit / Availability*):** ИТ-системы и данные надёжно доступны тогда, когда они нужны. *Пример:* **RAID**, **ИБП (USV)** и регулярные территориально разнесённые **резервные копии (Backups)** обеспечивают доступ к ERP-системе.

<!-- card -->
topic: zahlensysteme
slug: hex-zu-dezimal-af3c
tags: [ap1, zahlensysteme, hexadezimal, dezimal]

## Berechnen Sie: Welcher Dezimalwert entspricht der Hexadezimalzahl 0xAF3C? Zeigen Sie den Lösungsweg.

### DE
**Stellenwerte:** $A = 10,\; F = 15,\; 3 = 3,\; C = 12$

$$\begin{aligned}
\text{0xAF3C} &= 10 \cdot 16^3 + 15 \cdot 16^2 + 3 \cdot 16^1 + 12 \cdot 16^0 \\
&= 10 \cdot 4.096 + 15 \cdot 256 + 3 \cdot 16 + 12 \cdot 1 \\
&= 40.960 + 3.840 + 48 + 12 = \mathbf{44.860}
\end{aligned}$$

### RU
**Значения разрядов:** $A = 10,\; F = 15,\; 3 = 3,\; C = 12$

$$\begin{aligned}
\text{0xAF3C} &= 10 \cdot 16^3 + 15 \cdot 16^2 + 3 \cdot 16^1 + 12 \cdot 16^0 \\
&= 10 \cdot 4.096 + 15 \cdot 256 + 3 \cdot 16 + 12 \cdot 1 \\
&= 40.960 + 3.840 + 48 + 12 = \mathbf{44.860}
\end{aligned}$$

<!-- card -->
topic: zahlensysteme
slug: dezimal-zu-binaer-173
tags: [ap1, zahlensysteme, binaer, dezimal]

## Wandeln Sie die Dezimalzahl 173 in eine Binärzahl um und geben Sie den vollständigen Rechenweg an.

### DE
**Divisionsmethode (Restwertverfahren):**
- $173 : 2 = 86$, Rest **$1$**
- $86 : 2 = 43$, Rest **$0$**
- $43 : 2 = 21$, Rest **$1$**
- $21 : 2 = 10$, Rest **$1$**
- $10 : 2 = 5$, Rest **$0$**
- $5 : 2 = 2$, Rest **$1$**
- $2 : 2 = 1$, Rest **$0$**
- $1 : 2 = 0$, Rest **$1$**

Reste von **unten nach oben** lesen: **$173_{10} = 10101101_2$**.

*Probe:* $1 \cdot 2^7 + 0 \cdot 2^6 + 1 \cdot 2^5 + 0 \cdot 2^4 + 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 = 128 + 32 + 8 + 4 + 1 = 173$.

### RU
**Метод деления (Restwertverfahren):**
- $173 : 2 = 86$, остаток **$1$**
- $86 : 2 = 43$, остаток **$0$**
- $43 : 2 = 21$, остаток **$1$**
- $21 : 2 = 10$, остаток **$1$**
- $10 : 2 = 5$, остаток **$0$**
- $5 : 2 = 2$, остаток **$1$**
- $2 : 2 = 1$, остаток **$0$**
- $1 : 2 = 0$, остаток **$1$**

Читаем остатки **снизу вверх**: **$173_{10} = 10101101_2$**.

*Проверка:* $1 \cdot 2^7 + 0 \cdot 2^6 + 1 \cdot 2^5 + 0 \cdot 2^4 + 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 = 128 + 32 + 8 + 4 + 1 = 173$.

<!-- card -->
topic: algorithmen
slug: binaere-vs-lineare-suche2
tags: [ap1, algorithmen, suche, zeitkomplexitaet]

## Was ist der Unterschied zwischen einer binären Suche und einer linearen Suche? Berechnen Sie die maximale Anzahl Vergleiche bei 1024 Elementen.

### DE
- **Lineare Suche:** prüft Elemente nacheinander (auch für unsortierte Daten geeignet); Worst Case $O(n)$.
- **Binäre Suche:** setzt sortierte Daten voraus, vergleicht mit dem mittleren Element und halbiert den Suchbereich je Schritt (*Divide and Conquer*); Worst Case $O(\log n)$.
- **Max. Vergleiche bei $n = 1024$:**
  - Linear: $1024$ Vergleiche.
  - Binär: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ Vergleiche (bei $10$ Halbierungsschritten; $2^{10} = 1024$).

### RU
- **Линейный поиск (Lineare Suche):** проверяет элементы последовательно (подходит и для неотсортированных данных); Worst Case $O(n)$.
- **Бинарный поиск (Binäre Suche):** требует отсортированных данных, сравнивает со средним элементом и вдвое сокращает область поиска на каждом шаге (*Divide and Conquer*); Worst Case $O(\log n)$.
- **Макс. число сравнений при $n = 1024$:**
  - Линейный: $1024$ сравнения.
  - Бинарный: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ сравнений (при $10$ делениях пополам; $2^{10} = 1024$).

<!-- card -->
topic: systemtechnik
slug: ntfs-vs-ext4
tags: [ap1, systemtechnik, dateisysteme, linux, windows]

## Nennen Sie drei wesentliche Unterschiede zwischen den Dateisystemen NTFS und ext4. In welchem Einsatzbereich wird jeweils welches bevorzugt?

### DE
- **Betriebssystem / Kompatibilität:** **NTFS** ist das Standard-Dateisystem für **Windows** (nativ voll unterstützt); **ext4** ist das Standard-Dateisystem für **Linux** (unter Windows nur mit Zusatztools les-/schreibbar).
- **Rechteverwaltung:** **NTFS** nutzt detaillierte **ACLs** (*Access Control Lists*, Windows-Benutzer/Gruppen) und unterstützt Dateikompression/-verschlüsselung (**EFS**); **ext4** nutzt klassische **UNIX-Dateirechte** (*Owner/Group/Others*, `rwx`) sowie optionale **POSIX-ACLs**.
- **Struktur / Fragmentierung:** **NTFS** verwaltet Dateien über die **MFT** (*Master File Table*) und neigt stärker zur Fragmentierung; **ext4** nutzt **Inodes** und **Extents** (zusammenhängende Speicherblöcke), wodurch Fragmentierung geringer ausfällt.
- **Einsatzbereich:** **NTFS** bevorzugt für **Windows-Clients, Windows-Server** und interne Windows-Laufwerke; **ext4** bevorzugt für **Linux-Desktops, Linux-Server** und eingebettete Linux-Systeme.

### RU
- **ОС / совместимость:** **NTFS** — стандартная файловая система для **Windows** (полная нативная поддержка); **ext4** — стандартная файловая система для **Linux** (в Windows доступна только со сторонними утилитами).
- **Управление правами:** **NTFS** использует детальные списки **ACL** (*Access Control Lists*, пользователи/группы Windows) и поддерживает сжатие/шифрование файлов (**EFS**); **ext4** использует классические **права UNIX** (*Owner/Group/Others*, `rwx`) и опциональные **POSIX-ACL**.
- **Структура / фрагментация:** **NTFS** хранит метаданные в **MFT** (*Master File Table*) и сильнее подвержена фрагментации; **ext4** использует **Inodes** и **Extents** (непрерывные блоки данных), что снижает фрагментацию.
- **Область применения:** **NTFS** предпочтительна для **клиентских и серверных систем Windows**; **ext4** предпочтительна для **Linux-десктопов, Linux-серверов** и встраиваемых систем на базе Linux.

<!-- card -->
topic: systemtechnik
slug: hypervisor-typ-1-vs-typ-2
tags: [ap1, systemtechnik, virtualisierung, hypervisor]

## Was unterscheidet einen Typ-1-Hypervisor von einem Typ-2-Hypervisor? Nennen Sie jeweils ein Produktbeispiel und ein typisches Einsatzszenario.

### DE
- **Typ-1-Hypervisor (*Bare-Metal*):** läuft **direkt auf der physischen Hardware** ohne Host-Betriebssystem; sehr geringer **Overhead**, hohe Performance, Stabilität und Isolation.
  - *Produktbeispiel:* **VMware ESXi** *(auch Microsoft Hyper-V, Proxmox VE)*.
  - *Einsatzszenario:* **Rechenzentren / produktive Server-Virtualisierung** (z. B. Betrieb mehrerer Unternehmensserver auf einem Host).
- **Typ-2-Hypervisor (*Hosted*):** läuft als **Anwendung auf einem installierten Host-Betriebssystem** (z. B. Windows, Linux, macOS); höherer **Overhead** und geringere Performance, dafür einfache Einrichtung.
  - *Produktbeispiel:* **Oracle VirtualBox** *(auch VMware Workstation / Fusion)*.
  - *Einsatzszenario:* **Test-, Entwicklungs- und Lernumgebungen** auf Desktop-PCs/Laptops (z. B. Ausprobieren anderer Betriebssysteme).

### RU
- **Гипервизор 1-го типа (*Bare-Metal*):** работает **напрямую на физическом оборудовании** без хостовой ОС; минимальный **Overhead**, высокая производительность, стабильность и изоляция.
  - *Пример продукта:* **VMware ESXi** *(также Microsoft Hyper-V, Proxmox VE)*.
  - *Типичный сценарий:* **дата-центры / продуктивная виртуализация серверов** (например, запуск нескольких корпоративных серверов на одном хосте).
- **Гипервизор 2-го типа (*Hosted*):** запускается как **приложение поверх установленной хостовой ОС** (например, Windows, Linux, macOS); выше **Overhead** и ниже производительность, но проще в установке и настройке.
  - *Пример продукта:* **Oracle VirtualBox** *(также VMware Workstation / Fusion)*.
  - *Типичный сценарий:* **среды тестирования, разработки и обучения** на десктопах/ноутбуках (например, запуск других ОС для экспериментов).

<!-- card -->
topic: netzwerk
slug: dns-aufloesung
tags: [ap1, netzwerk, dns, protokolle]

## Beschreiben Sie den DNS-Auflösungsprozess, wenn ein Benutzer www.beispiel.de im Browser eingibt. Welche DNS-Server sind beteiligt?

### DE
1. **Lokaler Check:** Browser prüft **Browser-Cache**, **OS-Cache** und `hosts`-Datei. Bei Fehlschlag sendet er eine **rekursive Anfrage** an den konfigurierten DNS-Resolver.
2. **Rekursiver Resolver (*ISP-/DNS-Server*):** prüft seinen eigenen Cache; bei Fehlschlag führt er **iterative Abfragen** durch:
   - **Root-Nameserver (`.`):** kennt nicht die IP, verweist aber auf den zuständigen **TLD-Nameserver** für `.de`.
   - **TLD-Nameserver (`.de`, z. B. DENIC):** verweist auf den **autoritativen Nameserver** für `beispiel.de`.
   - **Autoritativer Nameserver (`beispiel.de`):** liefert die zugehörige **IP-Adresse** (*A-Record* für IPv4 / *AAAA-Record* für IPv6) samt **TTL** zurück.
3. **Antwort & Caching:** Der Resolver speichert den Eintrag für die Dauer der **TTL** im Cache und gibt die IP an den Client zurück; der Browser baut die Verbindung zum Webserver auf.

**Beteiligte DNS-Server:** Rekursiver Resolver, Root-Nameserver, TLD-Nameserver, Autoritativer Nameserver.

### RU
1. **Локальная проверка:** браузер проверяет **кэш браузера**, **кэш ОС** и файл `hosts`. При отсутствии записи он отправляет **рекурсивный запрос** настроенному DNS-резолверу.
2. **Рекурсивный резолвер (*DNS-сервер провайдера / сети*):** проверяет свой кэш; при отсутствии записи выполняет **итеративные запросы**:
   - **Корневой сервер (*Root-Nameserver*, `.`):** не знает IP, но указывает на нужный **TLD-Nameserver** для зоны `.de`.
   - **TLD-Nameserver (`.de`, напр. DENIC):** указывает на **авторитетный сервер имён** домена `beispiel.de`.
   - **Авторитетный сервер (*Autoritativer Nameserver*, `beispiel.de`):** возвращает **IP-адрес** (*A-Record* для IPv4 / *AAAA-Record* для IPv6) вместе с **TTL**.
3. **Ответ и кэширование:** резолвер кэширует запись на время **TTL** и передаёт IP клиенту; браузер устанавливает соединение с веб-сервером.

**Участвующие DNS-серверы:** рекурсивный резолвер, Root-Nameserver, TLD-Nameserver, авторитетный Nameserver.

<!-- card -->
topic: netzwerk
slug: ipv4-subnetting-10-0-0-0-8-500-hosts
tags: [ap1, netzwerk, subnetting, ipv4, cidr]

## Berechnen Sie: Ein Netzwerk 10.0.0.0/8 soll in Subnetze mit jeweils maximal 500 Hosts unterteilt werden. Welche Subnetzmaske benötigen Sie und wie viele Subnetze entstehen?

### DE
1. **Host-Bits bestimmen:** $2^h - 2 \ge 500$
   - $h = 8$: $2^8 - 2 = 254$ (zu klein)
   - $h = 9$: $2^9 - 2 = 510 \ge 500$ → **$9$ Host-Bits**
2. **Subnetzmaske / CIDR:**
   - Netz-Bits: $32 - 9 = 23$ → **`/23`**
   - Dezimal: **`255.255.254.0`** ($11111111.11111111.11111110.00000000$)
3. **Anzahl Subnetze:**
   - Zusätzliche Subnetz-Bits: $23 - 8 = 15$
   - Anzahl: $2^{15} = \mathbf{32.768}$ **Subnetze** *(je 512 Adressen / 510 nutzbare Hosts, Schrittweite 2 im 3. Oktett, z. B. `10.0.0.0/23`, `10.0.2.0/23`)*

### RU
1. **Определение host-битов:** $2^h - 2 \ge 500$
   - $h = 8$: $2^8 - 2 = 254$ (мало)
   - $h = 9$: $2^9 - 2 = 510 \ge 500$ → **$9$ host-битов**
2. **Маска подсети / CIDR:**
   - Биты сети: $32 - 9 = 23$ → **`/23`**
   - Десятичная: **`255.255.254.0`** ($11111111.11111111.11111110.00000000$)
3. **Количество подсетей:**
   - Заимствованные биты подсети: $23 - 8 = 15$
   - Количество: $2^{15} = \mathbf{32.768}$ **подсетей** *(по 512 адресов / 510 хостов, шаг 2 в 3-м октете, напр. `10.0.0.0/23`, `10.0.2.0/23`)*