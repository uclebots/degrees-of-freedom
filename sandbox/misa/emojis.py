import emoji
import demoji

from .constants import LANGUAGE
from .pipeline import Transformer
from dataclasses import dataclass

SKIN_TONES = {
    "light": "\U0001F3FB",
    "medium-light": "\U0001F3FC",
    "medium": "\U0001F3FD",
    "medium-dark": "\U0001F3FE",
    "dark": "\U0001F3FF"
}

emoji.config.load_language(LANGUAGE)

@dataclass
class EmojiOccurrence:
    chars: str
    start: int
    end: int
    desc: str

class EmojiFinder:
    def __init__(self, 
                 implementation: str = "emoji", 
                 include_skin_tone: bool = False,
                 logger=None):
        self.implementation = implementation
        self.include_skin_tone = include_skin_tone
        self.logger = logger
        if implementation == "emoji":
            self.finder = self._emoji_find
        elif implementation == "demoji":
            self.finder = self._demoji_find
        else:
            raise ValueError(f"Unknown implementation: {implementation}")
        
    def run(self, text: str) -> list[EmojiOccurrence]:
        return self.finder(text)
        
    def _emoji_find(self, text: str) -> list[EmojiOccurrence]:
        occurrences = []
        for match in emoji.analyze(text):
            chars = match.chars
            if not self.include_skin_tone:
                chars = "".join(c for c in chars if c not in SKIN_TONES.values())
            if chars:
                occurrences.append(EmojiOccurrence(chars=match.chars, start=match.value.start, end=match.value.end, desc=match.value.data))
        return occurrences
        
    def _demoji_find(self, text: str) -> list[EmojiOccurrence]:
        occurrences = []
        distinct_emojis = list(set(demoji.findall(text)))
        for i, char in enumerate(text):
            if char in distinct_emojis:
                start = i
                end = start + len(char)
                occurrences.append(EmojiOccurrence(chars=char, start=start, end=end, desc=""))
        return occurrences

class EmojiReplacer(Transformer):
    def __init__(self, skin_tone: bool = False, logger=None):
        super().__init__(logger)
        self.replacements = self._load_replacements("emojis_skin_tone.csv" if skin_tone else "emojis.csv")
        self.finder = EmojiFinder(implementation="emoji", include_skin_tone=skin_tone)

    def _load_replacements(self, filename: str) -> dict[str, str]:
        replacements = {}
        with open(filename, 'r') as f:
            for line in f:
                key, _, value = line.strip().split(',')
                replacements[key] = value
        return replacements
    
    def run(self, text: str) -> str:
        occurrences = self.finder.run(text)
        shift = 0
        for emoji_occurrence in occurrences:            
            if emoji_occurrence.chars in self.replacements:
                prev_space = " " if (emoji_occurrence.start + shift > 0 and text[emoji_occurrence.start + shift - 1] != " ") else ""
                after_space = " " if (emoji_occurrence.end + shift < len(text) and text[emoji_occurrence.end + shift] != " ") else ""
                replacement = prev_space + self.replacements[emoji_occurrence.chars] + after_space
                text = text[:emoji_occurrence.start + shift] + replacement + text[emoji_occurrence.end + shift:]
                shift += len(replacement) - len(emoji_occurrence.chars)
            else:
                self.logger.warning("[%s] Reemplazo no encontrado para emoji: %s %s. Texto: %s", self.__class__.__name__, emoji_occurrence.chars, emoji_occurrence.desc, text)
        return text
    
class EmojiReplacerWithSkinTone(EmojiReplacer):
    def __init__(self, logger=None):
        super().__init__(skin_tone=True, logger=logger)