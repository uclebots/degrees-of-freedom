from typing import List

import emoji
import demoji

from misa.constants import LANGUAGE

SKIN_TONES = {
    "light": "\U0001F3FB",
    "medium-light": "\U0001F3FC",
    "medium": "\U0001F3FD",
    "medium-dark": "\U0001F3FE",
    "dark": "\U0001F3FF"
}


emoji.config.load_language(LANGUAGE)


class EmojiFinder:
    def __init__(self, implementation: str = "emoji", include_skin_tone: bool = False):
        self.implementation = implementation
        self.include_skin_tone = include_skin_tone
        if implementation == "emoji":
            self.finder = self._emoji_find
        elif implementation == "demoji":
            self.finder = self._demoji_find
        else:
            raise ValueError(f"Unknown implementation: {implementation}")
        
    def run(self, text: str) -> dict[str]:
        return self.finder(text)
        
    def _emoji_find(self, text: str) -> dict[str, str]:
        occurrences = {}
        for match in emoji.analyze(text):
            chars = match.chars
            if not self.include_skin_tone:
                chars = "".join(c for c in chars if c not in SKIN_TONES.values())
            if chars:
                occurrences[chars] = emoji.EMOJI_DATA[chars]['es']
        return occurrences
        
    def _demoji_find(self, text: str) -> dict[str, str]:
        return demoji.findall(text)