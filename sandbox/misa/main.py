import argparse

from .constants import DATABASE_PATH
from .dataaccess import CommentsDataSet
from .preprocess import Preprocessor
from .vectorizer import BoW
from time import monotonic

from .logging import Logger

class DatasetCommands:
    @classmethod
    def add_parser(cls, parser):
        subparsers = parser.add_subparsers(dest="subcommand")
        subparsers.add_parser("ls", help="Lista los datasets disponibles")
        transform = subparsers.add_parser("transform", help="Transforma un dataset completo")
        transform.add_argument("--name", required=False,
                               help="Nombre del dataset a transformar, vacío para transformar el dataset completo")
        find = subparsers.add_parser("find", help="Encuentra comentarios que contengan un texto específico en un dataset")
        find.add_argument("--text", required=True, help="Texto a buscar en los comentarios")

    def __init__(self, args, logger=None):        
        self.args = args
        self.logger = logger
        
    def run(self):
        dataset = CommentsDataSet(DATABASE_PATH, logger=self.logger)
        if self.args.subcommand == "ls":
            self._list(dataset)
        elif self.args.subcommand == "transform":
            self._process(dataset)
        elif self.args.subcommand == "find":
            self._find(dataset)
        else:
            raise ValueError(f"Comando desconocido: {self.args.subcommand}")

    def _list(self, dataset):
        print("Datasets disponibles")
        print("--------------------")
        data = dataset.datasets
        for name in data:
            print(name, data[name].raw())
            
    def _process(self, dataset):
        if self.args.name:
            data = dataset.dataset(self.args.name).raw()
        else:
            data = dataset.dataset().raw()
        preprocessor = Preprocessor(quiet=True, logger=self.logger)
        documents = []
        for comment in data["text"]:
            transformed_comment = preprocessor.run(comment)
            documents.append(transformed_comment)
            # print(f"original: {comment}, transformado: {transformed_comment}")
            
        vocabulary, bow_matrix = BoW(documents).run()
        self.logger.info("Vocabulary length: %d", len(vocabulary))
        # for word in vocabulary:
        print(list(vocabulary))
        # print(f"Matriz BoW: {bow_matrix}")

    def _find(self, dataset):
        data = dataset.dataset().raw()
        found_comments = data[data["text"].str.contains(self.args.text, case=False, na=False)]
        for _, row in found_comments.iterrows():
            print(f"text: {row['text']}")

class SampleCommands:
    @classmethod
    def add_parser(cls, parser):
        parser.add_argument("--context", action="store_true", help="Muestra el contexto del comentario")

    def __init__(self, args, logger=None):
        self.args = args
        self.logger = logger

    def run(self):
        data = CommentsDataSet(DATABASE_PATH, logger=self.logger).dataset().raw().sample(n=1)
        comment = {"title": data["title"].iloc[0], 
           "text": data["text"].iloc[0], 
           "context_tweet": data["context_tweet"].iloc[0], 
           "body": data["body"].iloc[0]}
    
        
        print(comment.get("text"))
        if self.args.context:
            print(f"""\n ----------- Título ----------- \n{comment.get("title")}""")
            print(f"""\n ----------- Posteo original -----------\n{comment.get("context_tweet")}""")
            print(f"""\n ----------- Artículo -----------\n{comment.get("body")}""")
        
        print("----------------------------- Aplicación de filtros -----------------------------")    
        Preprocessor().run(comment.get("text"))
        

def main():
    logger = Logger.create()
    parser = argparse.ArgumentParser(
        prog="misa", 
        description="""Herramienta para procesar comentarios de Twitter y aplicar filtros de preprocesamiento.""",
        epilog="""Ejemplos: \n
        misa sample""")
    subparsers = parser.add_subparsers(dest="command")
    dataset_cmd = subparsers.add_parser("dataset", help="Procesa un dataset completo")
    sámple_cmd = subparsers.add_parser("sample", help="Muestra un comentario aleatorio y aplica los filtros de preprocesamiento")
    DatasetCommands.add_parser(dataset_cmd)
    SampleCommands.add_parser(sámple_cmd)

    args = parser.parse_args()
    if args.command == "dataset":
        DatasetCommands(args, logger=logger).run()
    elif args.command == "sample":
        SampleCommands(args, logger=logger).run()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()