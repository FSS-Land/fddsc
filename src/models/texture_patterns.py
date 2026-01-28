from typing import Dict, List

class TexturePatterns:
    _instance = None

    DEFAULT_PATTERNS = {
        "normal": ["NormalDX", "NormalGL", "norm", "nrm"],
        "color":  ["Color", "BaseColor", "Albedo", "Diffuse"],
        "rough":  ["Roughness", "Rough", "Roug"]
    }

    def __init__(self):
        self.patterns: Dict[str, List[str]] = self.DEFAULT_PATTERNS.copy()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def __getitem__(self, key):
        return self.patterns[key]

    def __setitem__(self, key, value):
        self.patterns[key] = value

    def items(self):
        return self.patterns.items()