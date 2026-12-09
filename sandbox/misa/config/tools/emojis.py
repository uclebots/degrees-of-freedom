from argparse import ArgumentParser
import sys

from misa.dataaccess import CommentsDataSet
from misa.constants import DATABASE_PATH
from misa.emojis import EmojiFinder

class EmojiTool:
    def load(self):
        dataset = CommentsDataSet(DATABASE_PATH)
        return dataset.dataset().raw()
    
    def all(self, skin_tone: bool) -> dict[str, str]:
        todo = self.load()
        emojis = {}

        finder = EmojiFinder(include_skin_tone=skin_tone)
        for comment in todo["text"]:
            emojis = dict(emojis, **finder.run(comment))

        return emojis
    
    def to_file(self, emojis: dict[str, str], filename: str = None, file = None):
        if filename:
            with open(filename, "w") as f:
                print("emoji,meaning,meaning_cleaned", file=f)
                for emoji, meaning in emojis.items():
                    f.write(f"{emoji},{meaning},{meaning.strip(":").replace('_', ' ')}\n")
        if file:
            print("emoji,meaning,meaning_cleaned", file=file)
            for emoji, meaning in emojis.items():
                file.write(f"{emoji},{meaning},{meaning.strip(':').replace('_', ' ')}\n")                
                
class EmojiToolCommandLine:
    def __init__(self):
        self.parser = ArgumentParser(description="Emoji Tool")
        self.parser.add_argument("--all", help="Busca todos los emojis en la base de datos", action="store_true")
        self.parser.add_argument("--no-skin-tone", help="Todos los emojis sin tono de piel", action="store_true")
        self.parser.add_argument("--filename", help="Archivo de salida", type=str, default=None, required=False)
    
    def run(self):
        args = self.parser.parse_args()
        tool = EmojiTool()
        
        if args.all:
            emojis = tool.all(skin_tone=not args.no_skin_tone)
        if args.filename:
            tool.to_file(emojis, args.filename)
        else:
            tool.to_file(emojis, file=sys.stdout)

if __name__ == "__main__":
    command_line = EmojiToolCommandLine()
    command_line.run()