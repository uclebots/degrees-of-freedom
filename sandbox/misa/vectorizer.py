from sklearn.feature_extraction.text import CountVectorizer

class BoW:
    def __init__(self, documents):
        self.documents = documents
        
    def run(self):
        vectorizer = CountVectorizer()
        X = vectorizer.fit_transform(self.documents)
        
        return vectorizer.get_feature_names_out(), X.toarray()