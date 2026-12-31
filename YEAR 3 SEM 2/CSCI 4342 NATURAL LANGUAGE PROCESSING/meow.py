# import the fst module
from nltk.draw import *
from nltk.nltk_contrib.fst.fst import *
# import the string module
import string

# Create the FST
f = FST('meow')

# Add states
states = ['1', '2', '3', '4', '5', '6']
for state in states:
    f.add_state(state)

# Define initial and final states
f.initial_state = '1'
f.set_final('6')

# Add transitions
# Basic identity transitions
f.add_arc('1', '2', ('m'), ('m'))
f.add_arc('2', '3', ('e'), ('e'))
f.add_arc('3', '4', ('o'), ('o'))
f.add_arc('4', '5', ('w'), ('w'))
f.add_arc('5', '6', ('!'), ('!'))

# Extra accepted transitions
f.add_arc('4', '6', ('w'), ('!'))   # w:!
f.add_arc('5', '5', ('w'), ('w'))    # w:ε
f.add_arc('5', '6', '', '!')   # ε:!


# Try some examples
print(f.transduce('m e o w !'.split()))  
print(f.transduce('m e o w'.split()))    
print(f.transduce('m e o w w !'.split()))
# Visualize
disp = FSTDisplay(f)
# disp.transduce("m e o w !".split())
# disp.loop()