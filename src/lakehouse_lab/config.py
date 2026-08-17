from dataclasses import dataclass

@dataclass(frozen=True)
class LabConfig:
    catalog: str
    raw_volume: str = "raw_landing"

    @property
    def volume_root(self) -> str:
        return f"/Volumes/{self.catalog}/bronze/{self.raw_volume}"

    def table(self, layer: str, name: str) -> str:
        return f"{self.catalog}.{layer}.{name}"
