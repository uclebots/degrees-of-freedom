import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import SnowballStemmer
from tidyX import TextPreprocessor
from .emojis import EmojiReplacer
from .pipeline import Transformer
from .logging import Logger
_SPACE = " "
_HASH = "#"
_MENTION_START = "@"
_WORD_ENDS = (_SPACE, _HASH)
_LANGUAGE = "spanish"
_PUNCTUATION = (_HASH, ",", ".", ":", ";", "¿", "?", "!", "¡", "-", "_")


class MentionsRemover(Transformer):
    def run(self, text: str) -> str:
        """
        Removes mentions from the given text.

        Args:
            text (str): The input text containing mentions.

        Returns:
            str: The text with mentions removed.
        """
        res = ""
        mention = 0
        for char in text:
            if mention:
                mention += 1
            if char == _MENTION_START:
                mention = 1
            if mention>1 and char in _WORD_ENDS:
                mention = 0
            if not mention:
                res += char
        return res.strip()
    
class StopWordsRemover(Transformer):
    def __init__(self, logger=None):
        super().__init__(logger)
        nltk.download('stopwords', quiet=True)
        self.stop_words = set(stopwords.words(_LANGUAGE))-set(["no", "ni", "sin"])


    def run(self, text):
        tokens = word_tokenize(text)
        filtered_tokens = [word for word in tokens if word.lower() not in self.stop_words]
        return " ".join(filtered_tokens)
    
class PunctuationRemover(Transformer):
        
    def run(self, text):
        res = []
        for c in text:
            if c not in _PUNCTUATION:
                res.append(c)
        return "".join(res)
                
class RepetitionRemover(Transformer):
    def run(self, text) -> str:
        return TextPreprocessor.remove_repetitions(text, exceptions=("r", "l"))        
            
class WordStemmer(Transformer):
    def __init__(self, logger=None):
        super().__init__(logger)
        self.stemmer = SnowballStemmer(_LANGUAGE)
        
    def run(self, text):
        tokens = word_tokenize(text)
        return " ".join([self.stemmer.stem(word) for word in tokens])
    
class Preprocessor:
    _TRANSFORMERS = (MentionsRemover, RepetitionRemover, PunctuationRemover, EmojiReplacer, StopWordsRemover, 
                WordStemmer # Sin 51655 vs 29956
                )
    
    def __init__(self, transformer_classes=None, quiet=False, logger=None):
        self.quiet = quiet
        self.logger = logger or Logger.create(self.__class__.__name__)
        self.transformers = [f(logger=self.logger) for f in (transformer_classes if transformer_classes is not None else (self._TRANSFORMERS))]

    def run(self, text):
        for transformer in self.transformers:
            if not self.quiet:
                print(transformer.__class__.__name__)
            text = transformer.run(text)
            if not self.quiet:
                print(text)
        return text
                