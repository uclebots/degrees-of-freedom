import emoji
import demoji

from .constants import LANGUAGE
from .pipeline import Transformer

SKIN_TONES = {
    "light": "\U0001F3FB",
    "medium-light": "\U0001F3FC",
    "medium": "\U0001F3FD",
    "medium-dark": "\U0001F3FE",
    "dark": "\U0001F3FF"
}

emoji.config.load_language(LANGUAGE)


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
        
    def run(self, text: str) -> dict[str]:
        return self.finder(text)
        
    def _emoji_find(self, text: str) -> dict[str, str]:
        occurrences = {}
        for match in emoji.analyze(text):
            chars = match.chars
            if not self.include_skin_tone:
                chars = "".join(c for c in chars if c not in SKIN_TONES.values())
            if chars:
                occurrences[match.chars] = emoji.EMOJI_DATA[chars]['es']
        return occurrences
        
    def _demoji_find(self, text: str) -> dict[str, str]:
        return demoji.findall(text)
    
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
        for emoji_chars, _ in self.finder.run(text).items():
            if emoji_chars in self.replacements:
                text = text.replace(emoji_chars, self.replacements[emoji_chars])
            else:
                self.logger.warning("No replacement found for emoji: %s", emoji_chars)
        return text
    
class EmojiReplacerWithSkinTone(EmojiReplacer):
    def __init__(self, logger=None):
        super().__init__(skin_tone=True, logger=logger)