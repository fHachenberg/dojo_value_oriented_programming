"""
Die offizielle Bananen-Volumen-Berechnung, herausgegeben als Bibliothek von der EU,
kann immer nur eine Banane zur Zeit bearbeiten und hält den Zustand intern. Darum 
haben wir hier einen Python-Wrapper geschrieben, der mehrere Subprozesse mit 
Bananenberechnungen verwaltet.

Um zu verstehen, wie dieser Wrapper funktioniert, lest bitte den Test 
`test_po_banana_volume.py::test_banana_volume_proxy_state_management`

Aufgaben:

1. Wie würdet ihr diesen Wrapper möglichst werteorientiert umbauen? Ihr müsst
   die öffentliche API dieses Wrappers NICHT konstant halten. Versucht ein 
   Refactoring in einer Kopie dieser Datei. 
   Falls ihr keine Idee habt oder euer Ergebnis vergleichen wollt,
   schaut in `value_oriented/banana_volume.py` nach.
2. Skizziert für den Ablauf in Test 
    `test_po_banana_volume.py::test_banana_volume_proxy_state_management`
   ein Zustandsdiagramm für alle hier relevanten Objekte. Tut das selbe für die
   werteorientierte Version. Seht ihr einen Unterschied?
2. Die Berechnung des Bananenvolumens soll nun auch noch von der Krümmung
   Ellipsizität der Banane abhängen. Das Backend hat bereits die neue Funktion
   implementiert. Erweitert den Wrapper entsprechend in dieser Version und in eurer
   werteorientierten Version. Unterscheidet sich der Aufwand?
3. Jemand hat herausgefunden, dass die Bananenberechnung in der EU-Bibliothek
   nur korrekt funktioniert, wenn stets die Länge vor allen anderen Größen gesetzt
   wird. Euer Wrapper soll verhindern, dass eine andere Reihenfolge genutzt wird.
   Bitte wechselt in `backends/banana_calculation.py` und nehmt die auskommentierten
   assert-Anweisungen wieder in Betrieb. 
   Denkt daran, die Tests wieder zum Laufen zu bringen. Vergleicht den Aufwand 
   zwischen place-oriented und value-oriented.

"""
import multiprocessing as mp
from typing import Optional

from backends.banana_calculation import banana_library, BananaManager


class BananaVolumeProxy:
    """
    Place-oriented Proxy-Klasse die das Interface 1:1 imitiert.
    Jede Instanz hat ihren eigenen Manager-Prozess mit geteiltem Zustand.
    """
    
    def __init__(self):
        self._manager: Optional[BananaManager] = None
        self._library_proxy = None
        self._girth: float = 0.0
        self._length: float = 0.0  
        self._sharpness_factor: float = 1.0
        self._start_subprocess()

    def _start_subprocess(self) -> None:
        """
        Startet einen Manager-Prozess mit der Basis-Bibliothek.
        """
        self._manager = BananaManager()
        self._manager.start()
        self._library_proxy = self._manager.BananaVolumeLibrary()
        
    def set_banana_girth(self, girth: float) -> None:
        """
        Setzt Umfang im Manager-Prozess und merkt sich Wert lokal.
        """
        if self._library_proxy:
            self._library_proxy.set_banana_girth(girth)

    def set_banana_length(self, length: float) -> None:
        """
        Setzt Länge im Manager-Prozess und merkt sich Wert lokal.
        """
        if self._library_proxy:
            self._library_proxy.set_banana_length(length)

    def set_banana_sharpness_factor(self, factor: float) -> None:
        """
        Setzt Formfaktor im Manager-Prozess und merkt sich Wert lokal.
        """
        if self._library_proxy:
            self._library_proxy.set_banana_sharpness_factor(factor)

    def calculate_banana_volume(self) -> float:
        """
        Lässt Manager-Prozess das Volumen berechnen.
        """
        if self._library_proxy:
            return self._library_proxy.calculate_banana_volume()
        return 0.0

    def cleanup(self) -> None:
        """
        Räumt Manager-Prozess auf.
        """
        if self._manager is not None:
            self._manager.shutdown()
            self._manager = None
            self._library_proxy = None

    def __del__(self):
        """Cleanup beim Objektabbau."""
        self.cleanup()


