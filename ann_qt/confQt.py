from dataclasses import dataclass
from pathlib import Path


@dataclass
class confQt:
    """Visuels propres à l'assistant qui utilise ann-qt."""

    asset: str = ""  # Dossier d'assets, avec les sous-dossiers light et dark
    icon: str = ""  # Icône des fenêtres (par défaut : icon.png dans asset)

    def __post_init__(self):
        if self.asset:
            asset = Path(self.asset).resolve()
            if not asset.is_dir():
                raise FileNotFoundError(f"[confQt] Dossier d'assets introuvable : '{asset}'")
            self.asset = f"{asset}/"
            if not self.icon and (asset / "icon.png").is_file():
                self.icon = str(asset / "icon.png")
        if self.icon:
            self.icon = str(Path(self.icon).resolve())
