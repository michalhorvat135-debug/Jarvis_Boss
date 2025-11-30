# jarvis_brain.py
from dataclasses import dataclass, field

@dataclass
class Floor:
    id: str
    name: str
    difficulty: str
    mission_type: str
    description: str

class JarvisBrain:
    auto_build: bool = False
    requires_approval: bool = True

    def __init__(self):
        self.floors = self._generate_floors()

    def _generate_floors(self):
        """Základní šablona pater B1–B10."""
        return {
            "B1": Floor("B1", "Initiation Hall", "Easy", "Tutorial",
                        "Základní orientace, první úkoly, výuka systému."),
            "B2": Floor("B2", "Combat Chamber", "Easy-Medium", "Combat",
                        "Trénink obrany, souboj s nízko-úrovňovými NPC."),
            "B3": Floor("B3", "Logic Core", "Medium", "Puzzle",
                        "Logické výzvy, odemykání kódů a přístupových bran."),
            "B4": Floor("B4", "Engineering Bay", "Medium", "Repair",
                        "Oprava zařízení, práce s energií a časové limity."),
            "B5": Floor("B5", "Stealth Sector", "Hard", "Stealth",
                        "Tichý průchod senzory, maskování, sabotáže."),
            "B6": Floor("B6", "Bio Lab", "Hard", "Survival",
                        "Kontaminace prostředí, správa zdrojů, medicína."),
            "B7": Floor("B7", "Security Grid", "Hard-Extreme", "Defense",
                        "Ovládání dronů, hackování kamer a ochrana objektů."),
            "B8": Floor("B8", "AI Nexus", "Extreme", "Boss",
                        "Souboj s experimentálním AI strážcem."),
            "B9": Floor("B9", "Quantum Core", "Extreme+", "Puzzle-Combat",
                        "Fyzika portálů, střet reality a logiky."),
            "B10": Floor("B10", "The Throne", "Legendary", "Final",
                         "Finální mise, Jarvis přebírá kontrolu nad vilou.")
        }

    def list_floors(self):
        """Vrátí přehled pater."""
        return [f"{f.id}: {f.name} ({f.difficulty})" for f in self.floors.values()]

    def request_build(self, floor_id):
        """Žádost o stavbu patra – vyžaduje schválení."""
        if self.auto_build:
            return f"⚙️ Stavím {floor_id} automaticky..."
        if self.requires_approval:
            return f"🟡 Schválení vyžadováno před stavbou {floor_id}."
        return f"✅ Stavím {floor_id}."

if __name__ == "__main__":
    jarvis = JarvisBrain()
    print(jarvis.request_build("B1"))
    print(jarvis.list_floors())