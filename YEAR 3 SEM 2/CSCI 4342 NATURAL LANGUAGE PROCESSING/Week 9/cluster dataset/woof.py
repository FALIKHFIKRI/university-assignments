import nltk
import string
import os
from collections import Counter

def get_tokens():
    os.chdir("C:/Users/FALIKH FIKRI/Documents/IIUM/YEAR 3 SEM 2/CSCI 4342 NATURAL LANGUAGE PROCESSING/Week 9/cluster dataset")
    with open('art1.dat', 'r') as article:
        text = article.read()
        lowers = text.lower()
        #remove punctuation
        no_punctuation = lowers.translate(string.punctuation)
        tokens = nltk.word_tokenize(no_punctuation)
        return tokens
    
tokens = get_tokens()
count = Counter(tokens)
print(count.most_common(10))

from nltk.corpus import stopwords
tokens = get_tokens()
filtered = [w for w in tokens if not w in stopwords.words('english')]
count = Counter(filtered)
print(count.most_common(10))

from nltk.stem.porter import *

def stem_tokens(tokens, stemmer):
    stemmed = []
    for item in tokens:
        stemmed.append(stemmer.stem(item))
    return stemmed

stemmer = PorterStemmer()
stemmed = stem_tokens(filtered, stemmer)
count = Counter(stemmed)
print(count.most_common(10))

import nltk
import string
import os
import math
from collections import Counter
from nltk.stem.porter import PorterStemmer
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

path = 'C:/Users/FALIKH FIKRI/Documents/IIUM/YEAR 3 SEM 2/CSCI 4342 NATURAL LANGUAGE PROCESSING/Week 9/cluster dataset'

token_dict = {}
stemmer = PorterStemmer()

def stem_tokens(tokens, stemmer):
    stemmed = []
    for item in tokens:
        stemmed.append(stemmer.stem(item))
    return stemmed

def tokenize(text):
    tokens = nltk.word_tokenize(text)
    stems = stem_tokens(tokens, stemmer)
    return stems

for subdir, dirs, files in os.walk(path):
    for file in files:
        file_path = subdir + os.path.sep + file
        article = open(file_path, 'r')
        text = article.read()  
        lowers = text.lower()
        no_punctuation = lowers.translate(str.maketrans('', '', string.punctuation))
        token_dict[file] = no_punctuation

tfidf = TfidfVectorizer(tokenizer=tokenize, stop_words='english')
tfs = tfidf.fit_transform(token_dict.values())

def k_means()