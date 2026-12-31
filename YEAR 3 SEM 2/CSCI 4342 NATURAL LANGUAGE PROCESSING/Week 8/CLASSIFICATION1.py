def gender_features(word):
    return {
        'first_letter': word[0].lower(),
        'last_letter': word[-1].lower(),
        'first2': word[:2].lower(),
        'last2': word[-2:].lower()
    }

from nltk.corpus import names
import random
names = ([(name, 'male') for name in names.words('male1.txt')] +
         [(name, 'female') for name in names.words('female1.txt')])
import random
random.shuffle(names)

split_point = int(len(names) * 0.8)
featuresets = [(gender_features(n), gender) for (n, gender) in names]
train_set, test_set = featuresets[:split_point], featuresets[split_point:]

classifier = nltk.NaiveBayesClassifier.train(train_set)
classifier.classify(gender_features('Neo'))
'male'
classifier.classify(gender_features('Trinity'))
'female'
print(nltk.classify.accuracy(classifier, test_set))
classifier.show_most_informative_features(5)