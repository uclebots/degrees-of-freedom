from argparse import ArgumentParser

from misa.dataaccess import CommentsDataSet
from misa.constants import DATABASE_PATH
from misa.emojis import EmojiFinder

class EmojiTool:
    def load(self):
        dataset = CommentsDataSet(DATABASE_PATH)
        return dataset.dataset().raw()
    
    def all(self):
        todo = self.load()
        emojis = {}

        finder = EmojiFinder()
        for comment in todo["text"]:
            emojis = dict(emojis, **finder.run(comment))

        return emojis
    
class EmojiToolCommandLine:
    def __init__(self):
        self.parser = ArgumentParser(description="Emoji Tool")
        self.parser.add_argument("--all", help="Busca todos los emojis en la base de datos", action="store_true")
    
    def run(self):
        args = self.parser.parse_args()
        tool = EmojiTool()
        
        if args.all:
            emojis = tool.all()
            for emoji, meaning in emojis.items():
                print(f"{emoji}: {meaning}")

if __name__ == "__main__":
    command_line = EmojiToolCommandLine()
    command_line.run()