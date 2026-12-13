import argparse

from .constants import DATABASE_PATH
from .dataaccess import CommentsDataSet
from .preprocess import MentionsRemover, PunctuationRemover, StopWordsRemover, WordStemmer
from .emojis import EmojiReplacer
from time import monotonic

_FILTERS = (MentionsRemover, EmojiReplacer, StopWordsRemover, WordStemmer)

def random_comment():
    start = monotonic()    
    data = CommentsDataSet(DATABASE_PATH).dataset().raw().sample(n=1)
    res = {"title": data["title"].iloc[0], 
           "text": data["text"].iloc[0], 
           "context_tweet": data["context_tweet"].iloc[0], 
           "body": data["body"].iloc[0]}
    elapsed = monotonic() - start
    print(f"Elegir un comentario random tomó {elapsed:.3f} segundos.")
    return res

def dataset(name):
    start = monotonic()    
    data = CommentsDataSet(DATABASE_PATH).dataset(name).raw()
    for comment in data["text"]:
        text = comment
        for filter in _FILTERS:
            text = filter().run(text)
        print(text)
    elapsed = monotonic() - start
    print(f"procesar {len(data)} los comentarios tomó {elapsed:.3f} segundos.")
    

def main():
    parser = argparse.ArgumentParser(
        prog="misa", 
        description="""Determina si un comentario corresponde a discurso de odio y muestra cómo lo hace paso a paso.
                    Sin comentario elige uno del conjunto de datos de entrenamiento.""",
        epilog="""Ejemplo: misa "que mal le pega el alcohol" """)
    parser.add_argument("comment", nargs="?", default="", help="Comentario, vacío para elegir uno de los datos de entrenamiento")
    parser.add_argument("--context", default=False, nargs=1)
    parser.add_argument("--mode", default="random", nargs=1)
    parser.add_argument("--name", required=True, nargs=1)
    
    args = parser.parse_args()
    
    if args.mode == "random":
        comment = {"text": args.comment} if args.comment else random_comment()
        
        print(comment.get("text"))
        if args.context:
            print(f"""\n ----------- Título ----------- \n{comment.get("title")}""")
            print(f"""\n ----------- Posteo original -----------\n{comment.get("context_tweet")}""")
            print(f"""\n ----------- Artículo -----------\n{comment.get("body")}""")
        
        print("----------------------------- Aplicación de filtros -----------------------------")    
        text = comment.get("text")
        for filter in _FILTERS:
            print(filter.__name__)
            text = filter().run(text)
            print(text)
    else:
        print(f"Procesando dataset {args.name[0]}")
        dataset(args.name[0])

if __name__ == "__main__":
    main()