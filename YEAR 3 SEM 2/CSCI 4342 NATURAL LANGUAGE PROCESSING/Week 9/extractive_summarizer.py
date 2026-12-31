import pandas as pd
import numpy as np
data1 = """my name is suriani. It is my pleasure to be given the opportunity to talk about nlp for this event"""
data2 = """Deep learning is a type of machine learning that uses artificial neural
networks to learn from data. Artificial neural networks are inspired by the human
brain. They can be used to solve a wide variety of problems,including image
recognition, natural language processing, and speech recognition."""
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords

def solve(text):
    stopwords1 = set(stopwords.words("english"))
    words = word_tokenize(text)
    freqTable = {}

    for word in words:
      word = word.lower()

      if word in stopwords1:
         continue

      if word in freqTable:
         freqTable[word] += 1
      else :
         freqTable[word] = 1


    sentences = sent_tokenize(text)
    sentenceValue = {}
   
    for sentence in sentences:
   
      for word, freq in freqTable.items():
         if word in sentence.lower():
            if sentence in sentenceValue:
               sentenceValue[sentence] += freq
            
            else :
               sentenceValue[sentence] = freq

    sumValues = 0

    for sentence in sentenceValue:
        sumValues += sentenceValue[sentence]
        avg = int(sumValues / len(sentenceValue))

    summary = ''

    for sent in sentences:
        if (sent in sentenceValue) and(sentenceValue[sent] > (1.1 * avg)):
            summary += "" + sent
    return summary

print(solve(data1))
print('\n')
print(solve(data2))
