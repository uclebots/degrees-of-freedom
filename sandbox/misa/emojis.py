from typing import List

import emoji
import demoji

from misa.constants import LANGUAGE



emoji.config.load_language(LANGUAGE)


class EmojiFinder:
    def __init__(self, implementation: str = "emoji"):
        self.implementation = implementation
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
            occurrences[match.chars] = match.value.data['es']
        return occurrences
        
    def _demoji_find(self, text: str) -> dict[str, str]:
        return demoji.findall(text)