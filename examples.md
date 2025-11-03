
### Problem 1: Config-Loader

Das Modul kann Textdateien mit einer obskuren, imperativen Syntax einlesen.
Diese beschreiben eine Kollektion von Photovoltaik-Anlagen mit unterschiedlichen
Spezifikationen. Die Befehle sehen so aus:

```
UNIT 6
AREA 24.2
MAX_VOLTAGE 436.3
```

Man kann eine Datei mit solchen Einstellungen einladen und dann die Gesamtsumme 
und Durchschnittswerte der Spezifikationen berechnen und ausgeben lassen.

Die place-oriented Implementierung hat eine Extra-Klasse für die Liste der
Anlagen und eine Extra-Klasse für jede einzelne Anlage. 

```python

@dataclass
class Unit:
    index: int
    area: float = 0.0
    voltage: float = 0.0

    def parse_line(self, line: str):
        ...

@dataclass
class UnitCollection:
    units: list[Unit]
    sum_voltage: float = 0.0
    sum_area: float = 0.0
    avg_voltage: float = 0.0
    avg_area: float = 0.0

    def parse_file(self, filename: Path):
        ...

```

Die value-oriented Implementierung 

### Problem 2: Einkaufswagen-API

Ein Einkaufswagen eines Online-Shops, in denen Gegenstände hinzugefügt, ihre Anzahl
geändert oder der Gesamtpreis inklusive Rabatt berechnet werden kann. Die API
erwartet eine Kundennummer und Product-IDs.

In der place-oriented Implementierung ist der Einkaufswagen Instanz einer speziellen 
Klasse, an welcher es Methoden für primitive Operationen gibt

- add_product
- (private) update_sum
- (private) apply_discount
- get_sum

Sie wird aus einer Datenbank deserialisiert, verändert und dann wieder zurück geschrieben.

In der value-oriented Implementierung ist der Einkaufswagen eine simple, unveränderliche
Liste von Product-IDs. Er wird aus der Datenbank gelesen und wieder zurück geschrieben.

### Problem 3: Library-Wrapper

Eine Bibliothek zur Berechnung des Volumens einer Banane kann nur eine Banane
zur gleichen Zeit berechnen. Deswegen gibt es obendrauf einen Wrapper, der jede
Berechnung in einem eigenen Subprozess durchführt. z.B. gibt es folgende Methoden
an der Basis-Bibliothek

```python
def set_banana_girth(girth: float):
    ...
def set_banana_length(length: float):
    ...
def set_banana_sharpness_factor(factor: float):
    ...
def calculate_banana_volume() -> float:
    ...
```

In der place-oriented Implementierung wird dieses Interface der Basis-Bibliothek
per Proxy 1:1 imitiert. Für jede Instanz dieser Proxy-Klasse hat man obige
Methoden und daran hängt ein Prozess.

In der value-oriented Implementierung sind die in obigen Methoden gesetzten Daten
alle in einer frozen dataclass enthalten und diese wird an den jeweiligen Subprocess
geschickt über ein calculate-Interface.

### Problem 4: Koordinatensystem-Baum

Die place-oriented Implementierung beschreibt einen Baum von Koordinatensystemen
über eine Klasse, die einen einzelnen Baumknoten beschreibt. Man kann dann für
ein Koordinatensystem im Baum seine Relativlage zu einem anderen Koordinatensystem
berechnen.

Die place-oriented Implementierung beschreibt dies als Klasse für ein einzelnes Koordinaten-
system, die auf Kinder-Koordinatensysteme verweist und Methoden trägt:

- Kind hinzufügen
- Kind entfernen
- Matrix ändern
- Relativlage berechnen zu einem anderen KS (über Pointer identifiziert)

Die value-oriented Implementierung beschreibt als Klasse den ganzen Baum und 
identifiziert jedes KS mit einem Index. Die einzige Methode an der Klasse ist,
die Relativlage zwischen zwei KS zu berechnen. 

### Problem 5: ImageGen-GUI

Eine PyQt5-GUI, die Eingabefelder

- Gegenstand des Bildes
- Zu vermeidende Gegenstände
- Stil des Bildes
- Zu vermeidender Stil

hat und beim Klick auf "Generate" ein Bild generiert (nur als Dummy hier) und 
in dem Dialog anzeigt. 

Die place-oriented Implementierung nutzt Slots, die Eigenschaften an dem Dialog-Objekt
einzeln ändern und Generate liest diese dann aus, schickt sie an die Gen-API und zeigt
das Ergebnis an.

Die value-oriented Implementierung führt einen Typ ein für den Inhalt des Formulars, wo
jedes Eingabefeld eine eigene Eigenschaft darstellt. Dann gibt es am Dialog nur noch eine
getState und setState-Routine, die von allen connects gerufen werden als Slot. Der
Generate-Knopf holt sich diesen Wert der Eingabe per `getState`, schickt ihn an die Gen-API
und zeigt das Ergebnis an.
