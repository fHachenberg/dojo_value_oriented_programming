# Wertorientierter vs ortsorientierter Code

Ziel dieses Dojos ist

- euch ein besseres Gefühl dafür zu vermitteln, wann Code auf Werte-Semantik 
  und wann er auf Orts-Semantik basiert.
- euch davon zu überzeugen, dass im Allgemeinen wertorientierter Code zu
  bevorzugen und ortsorientierter Code zu vermeiden ist.  

## In a nutshell, was sind Werte noch mal?

- unveränderlich
- vergleichbar, sortierbar

## In a nutshell, was sind Orte noch mal?

- veränderbar
- gibt es immer nur 1x
- nicht vergleichbar außer auf Identität (das "selbe"?)

## In a nutshell, was ist wertorientierte Programmierung noch mal?

- Unveränderliche Objekte
- Generische statt spezifische Datenstrukturen. Nutzung von `list[str]` statt einer 
  handgeschriebenen Klasse, die `append()`- und `remove()`-Methode hat.

Die Nutzung von generischen Datenstrukturen funktioniert nur, weil diese unveränderlich
sind. Denn so kann alle Logik/Constraints in die Konstruktion und Transformation dieser
Werte gepackt werden und die Ergebnisse selber müssen kein spezifisches Verhalten 
transportieren.

## Checkliste für wertorientierten Code

"Pure functional" Sprachen wie Haskell treiben die Idee von Werten ins Extrem. 
In populären Sprachen wie C++ und Python wird es nie möglich sein, den selben Grad
an "Wertorientierung" zu erreichen. Dennoch kann man den Code bewusst so schreiben,
dass er unter den gegebenen Umständen möglichst wertorientiert ist. Welche *möglichen* Kriterien können wir dafür formulieren? 

- Im Code wird die Logik dadurch implementiert, dass Werte verglichen werden.
- Das Programm ist wie eine Pipeline: Vorne stopft man Werte hinein, hinten kommen
  andere Werte heraus.
- Objekte sind transparent aus generischen Datenstrukturen aufgebaut.
- Nachdem ein Objekt initialisiert wurde, wird es nicht mehr verändert.
- Funktionen geben ihre Ergebnisse als Rückgabewerte heraus.
- Objekte werden ohne Synchronisierungscode zwischen Threads geteilt.
- Serialisierung/Deserialisierung ist simpel.
- Objekte in verschiedenen Threads/Prozessen unterhalten sich nicht
  über zustandsabhängige Kommandos, sondern über Werte.

## Checkliste für ortsorientierten Code

- Das Programmverhalten hängt vom Zustand globaler Variablen ab.
- Das Programm nutzt großflächig Locks und Mutices.
- Der Programmzustand ergibt sich aus einer Reihe von Interaktionen, die in genau
  der richtigen Reihenfolge erfolgen müssen.
- Neue Daten ersetzen alte Daten im Programmfluss.
- Tests können nur so geschrieben werden, dass das zu prüfende Ergebnis des Tests
  mit vielen einzelnen Assertions abgeprüft wird.

## Quiz 1

## Teamarbeit

Sucht euch eine der Aufgaben aus und öffnet die Dateien im jeweiligen Unterverzeichnis
im Ordner `place_oriented`. Der Code hängt in vielen Fällen von Code in `backends` ab.
Hier solltet ihr eigentlich nichts ändern, aber es sei euch auch nicht grundsätzlich
verboten.

Löst die im Kopf der Datei beschriebenen Aufgaben.
Unser vorrangiges Ziel heute ist eine bessere Intuition dafür zu entwickeln, was
ortsorientierte und wertorientierte Programmierung unterscheidet. Versucht deshalb, hauptsächlich über Werte und Orte zu sprechen und andere Aspekte auszuklammern.
Falls ihr merkt, dass ihr mit einem Beispiel keinen Erkenntnisfortschritt erreicht
oder aus Gründen stecken bleibt, die nichts mit Werten und Orten zu tun haben,
wechselt einfach zu einem anderen Beispiel! Zögert nicht, GPT zu nutzen, um schneller zu experimentieren. Lasst euch aber nicht abnehmen, Werte und Orte tiefer gedanklich
zu verarbeiten.

Die folgende Liste soll euch einen Hinweis geben, worauf im jeweiligen Beispiel der Fokus gelegt wurde:

- `config_loader.py`: Unveränderlichkeit, Vergleichbarkeit
- `banana_volumne.py`: Wie kommuniziert man werteorientiert mit einem Subprozess?
- `coordinate_system.py`: Ist ein Koordinatensystem in einem Baum ein Wert?
- `image_generation_gui.py`: Umschreiben einer GUI in eine werteorientierte Variante


## Quiz 2