# import the fst module
from nltk.draw import *
from nltk.nltk_contrib.fst.fst import *
# import the string module
class myFST(FST):    
    def recognize(self, iput, oput):
        self.inp = list(iput)
        self.outp = list(oput)
        if list(oput) == self.transduce(list(iput)):
            return True
        else:
            return False

# Create a new instance of the FST
f = myFST('num_to_italian')

# Add necessary states
f.add_state('start')
f.initial_state = 'start'
f.add_state('end')
f.set_final('end')

# Add arcs for numbers 0–49 based on the Italian transliteration table
# Each arc uses string input/output — so we wrap entire words in square brackets as per your instructions

pairs = {
    '0': 'zero',
    '1': 'uno',
    '2': 'due',
    '3': 'tre',
    '4': 'quattro',
    '5': 'cinque',
    '6': 'sei',
    '7': 'sette',
    '8': 'otto',
    '9': 'nove',
    '10': 'dieci',
    '11': 'un-dici',
    '12': 'do-dici',
    '13': 'tre-dici',
    '14': 'quattor-dici',
    '15': 'quin-dici',
    '16': 'se-dici',
    '17': 'dici-assette',
    '18': 'dici-otto',
    '19': 'dici-annove',
    '20': 'ven-ti',
    '21': 'vent-uno',
    '22': 'venti-due',
    '23': 'venti-tré',
    '24': 'venti-quattro',
    '25': 'venti-cinque',
    '26': 'venti-sei',
    '27': 'venti-sette',
    '28': 'venti-otto',
    '29': 'venti-nove',
    '30': 'trent-uno',
    '31': 'trent-uno',
    '32': 'trenta-due',
    '33': 'trenta-tré',
    '34': 'trenta-quattro',
    '35': 'trenta-cinque',
    '36': 'trenta-sei',
    '37': 'trenta-sette',
    '38': 'trenta-otto',
    '39': 'trenta-nove',
    '40': 'quar-anta',
    '41': 'quarant-uno',
    '42': 'quaranta-due',
    '43': 'quaranta-tré',
    '44': 'quarant-aquattro',
    '45': 'quaranta-cinque',
    '46': 'quaranta-sei',
    '47': 'quaranta-sette',
    '48': 'quarant-otto',
    '49': 'quaranta-nove'
}

# Add all the arcs using the table
for k, v in pairs.items():
    f.add_arc('start', 'end', ('[' + k + ']'), ('[' + v + ']'))

# Transduction test
test_input = "[49]"   # input as string
expected_output = "[venti-tré]"

print(f"Testing input: {test_input}")
if f.recognize(test_input, expected_output):
    print(expected_output)
    print("accept")
else:    
    print("reject")

# Optional: Visual display (if using Jupyter-like environment)
disp = FSTDisplay(f)
