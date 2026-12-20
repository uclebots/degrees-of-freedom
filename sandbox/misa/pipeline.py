from abc import ABC, abstractmethod

class Transformer(ABC):
    def __init__(self, logger=None):
        self.logger = logger
        
    @abstractmethod
    def run(self, text: str) -> str:
        pass
