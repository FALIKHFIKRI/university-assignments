from nltk.nltk_contrib.fst.fst import *

class myFST(FST):    
    def recognize(self, iput, oput):
        self.inp = iput.split()
        self.outp = oput.split()
        result = self.transduce(self.inp)
        return self.outp == result

# Define FST
f = myFST('eng_to_ita')

# States
states = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
for state in states:
    f.add_state(state)

f.initial_state = '1'

# Explicit arcs (you can expand as needed for more complex number structures)

# Basic numbers
f.add_arc('1', '2', ('one',), ('uno',))      # 1 → 2
f.add_arc('2', '3', ('two',), ('due',))      # 2 → 3
f.add_arc('3', '4', ('three',), ('tre',))    # 3 → 4
f.add_arc('4', '5', ('four',), ('quattro',)) # 4 → 5
f.add_arc('5', '6', ('five',), ('cinque',))  # 5 → 6
f.add_arc('6', '7', ('six',), ('sei',))      # 6 → 7
f.add_arc('7', '8', ('seven',), ('sette',))  # 7 → 8
f.add_arc('8', '9', ('eight',), ('otto',))   # 8 → 9
f.add_arc('9', '10', ('nine',), ('nove',))   # 9 → 10

# Teens
f.add_arc('1', '2', ('ten',), ('dieci',))
f.add_arc('2', '3', ('eleven',), ('undici',))
f.add_arc('3', '4', ('twelve',), ('dodici',))
f.add_arc('4', '5', ('thirteen',), ('tredici',))
f.add_arc('5', '6', ('fourteen',), ('quattordici',))
f.add_arc('6', '7', ('fifteen',), ('quindici',))

# Tens
f.add_arc('1', '2', ('twenty',), ('venti',))   # 1 → 2
f.add_arc('2', '3', ('thirty',), ('trenta',))  # 2 → 3
f.add_arc('3', '4', ('forty',), ('quaranta',)) # 3 → 4
f.add_arc('4', '5', ('fifty',), ('cinquanta',))# 4 → 5
f.add_arc('5', '6', ('ninety',), ('novanta',)) # 5 → 6

# Compound number example: ninety nine = novantanove
f.add_arc('1', '2', ('ninety',), ('novanta',)) # 1 → 2
f.add_arc('2', '3', ('nine',), ('nove',))      # 2 → 3

# Larger scales
f.add_arc('1', '2', ('hundred',), ('cento',))   # 1 → 2
f.add_arc('2', '3', ('thousand',), ('mila',))   # 2 → 3
f.add_arc('3', '4', ('million',), ('milione',)) # 3 → 4

# Final states
f.set_final('3')
f.set_final('4')
f.set_final('5')
f.set_final('6')
f.set_final('7')
f.set_final('8')
f.set_final('9')
f.set_final('10')

# Input + check
print("Enter English number in words (e.g., 'ninety nine'):")
eng_input = input().strip().lower()
tokens = eng_input.split()

# Simple mapping (for validation)
basic_map = {
    "one": "uno", "two": "due", "three": "tre", "four": "quattro",
    "five": "cinque", "six": "sei", "seven": "sette", "eight": "otto",
    "nine": "nove", "ten": "dieci", "eleven": "undici", "twelve": "dodici",
    "thirteen": "tredici", "fourteen": "quattordici", "fifteen": "quindici",
    "twenty": "venti", "thirty": "trenta", "forty": "quaranta",
    "fifty": "cinquanta", "ninety": "novanta", "hundred": "cento",
    "thousand": "mila", "million": "milione"
}

ita_output = " ".join([basic_map.get(tok, '?') for tok in tokens])

if f.recognize(eng_input, ita_output):
    print("Italian:", ita_output)
    print("accept")
else:
    print("reject")
