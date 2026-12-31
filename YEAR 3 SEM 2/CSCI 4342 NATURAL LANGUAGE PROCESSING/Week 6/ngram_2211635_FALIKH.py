import re
import os
import math
from collections import defaultdict

def ngram():

    os.chdir("C:\\Users\\FALIKH FIKRI\\Documents\\IIUM\\YEAR 3 SEM 2\\CSCI 4342 NATURAL LANGUAGE PROCESSING\\Week 6")

    with open("text-ngram.dat", "r") as rfile:
        lines = rfile.readlines()

    # Dictionaries for n-grams
    unigram = defaultdict(int)
    bigram = defaultdict(int)
    trigram = defaultdict(int)

    # Process each line (sentence)
    for line in lines:
        tokens = line.strip().split()
        for i in range(len(tokens)):
            unigram[tokens[i]] += 1
            if i >= 1:
                bigram[(tokens[i - 1], tokens[i])] += 1
            if i >= 2:
                trigram[(tokens[i - 2], tokens[i - 1], tokens[i])] += 1

    # Vocabulary size (unique unigrams)
    V = len(unigram)

    # Test sentence
    test_sentence = "<s> My train offered free food with free seats </s>"
    test_tokens = test_sentence.strip().split()

    # Calculate log likelihood with Laplace smoothing
    log_likelihood = 0.0
    for i in range(2, len(test_tokens)):
        w1, w2, w3 = test_tokens[i - 2], test_tokens[i - 1], test_tokens[i]
        tri_count = trigram[(w1, w2, w3)]
        bi_count = bigram[(w1, w2)]

        # Laplace smoothing
        prob = (tri_count + 1) / (bi_count + V)
        log_likelihood += math.log(prob)  # natural log

    # Calculate entropy
    entropy = -1 * (log_likelihood / (len(test_tokens) - 2))  # since trigrams start from i=2

    # Calculate perplexity
    perplexity = math.exp(entropy)

    print(f"\nLog Likelihood: {log_likelihood:.4f}")
    print(f"Entropy: {entropy:.4f}")
    print(f"Perplexity: {perplexity:.4f}")

if __name__ == "__main__":
    ngram()