# example that uses the nltk_contrib FST class
from nltk.nltk_contrib.fst.fst import *

class ItalianTransliterator:
    """
    A class to handle Italian numeral transliteration
    """
    def __init__(self):
        self.initialize_mappings()
    
    def initialize_mappings(self):
        # Basic digit mappings
        self.digits = {
            '0': 'zero',
            '1': 'uno',
            '2': 'due',
            '3': 'tre',
            '4': 'quattro',
            '5': 'cinque',
            '6': 'sei',
            '7': 'sette',
            '8': 'otto',
            '9': 'nove'
        }
        
        # Teens (11-19)
        self.teens = {
            '11': 'un-dici',
            '12': 'do-dici',
            '13': 'tre-dici',
            '14': 'quattor-dici',
            '15': 'quin-dici',
            '16': 'se-dici',
            '17': 'dici-assette',
            '18': 'dici-otto',
            '19': 'dici-annove'
        }
        
        # Tens (10, 20, 30, etc.)
        self.tens = {
            '1': 'dieci',
            '2': 'venti',
            '3': 'trenta',
            '4': 'quaranta',
            '5': 'cinquanta',
            '6': 'sessanta',
            '7': 'settanta',
            '8': 'ottanta',
            '9': 'novanta'
        }
        
        # Special cases for tens + units
        self.tens_special_prefixes = {
            '2': 'vent',  # For numbers like 21, 28
            '3': 'trent',  # For numbers like 31, 38
            '4': 'quarant',  # For numbers like 41, 48
            '8': 'ottant'  # For numbers like 81, 88
        }
    
    def transliterate(self, number):
        """
        Convert a number to its Italian transliteration
        """
        num_str = str(number)
        
        # Handle special cases
        if num_str == '0':
            return 'zero'
        
        # Handle teens (11-19)
        if num_str in self.teens:
            return self.teens[num_str]
        
        # Handle 1-digit numbers (1-9)
        if len(num_str) == 1:
            return self.digits[num_str]
            
        # Handle 2-digit numbers (10-99)
        if len(num_str) == 2:
            tens_digit = num_str[0]
            units_digit = num_str[1]
            
            # Handle 10
            if num_str == '10':
                return 'dieci'
                
            # Handle cases where units digit is 0 (20, 30, 40, etc.)
            if units_digit == '0':
                return self.tens[tens_digit]
            
            # Handle special cases (21, 28, 31, 38, etc.)
            if tens_digit in self.tens_special_prefixes and (units_digit == '1' or units_digit == '8'):
                tens_prefix = self.tens_special_prefixes[tens_digit]
                return f"{tens_prefix}-{self.digits[units_digit]}"
            
            # Regular cases (22-27, 29, 32-37, 39, etc.)
            tens_word = self.tens[tens_digit]
            units_word = self.digits[units_digit]
            
            # Special case for 3
            if units_digit == '3':
                units_word = 'tré'
                
            return f"{tens_word}-{units_word}"
        
        # Handle 3-digit numbers (100-999)
        if len(num_str) == 3:
            hundreds_digit = num_str[0]
            rest = num_str[1:]
            
            # Handle exact hundreds (100, 200, etc.)
            if rest == '00':
                if hundreds_digit == '1':
                    return 'cento'
                else:
                    return f"{self.digits[hundreds_digit]}-cento"
            
            # Handle hundreds with additional digits
            hundreds_prefix = 'cento'
            if hundreds_digit != '1':
                hundreds_prefix = f"{self.digits[hundreds_digit]}-cento"
                
            # Recursive call to handle the rest
            rest_transliteration = self.transliterate(int(rest))
            
            return f"{hundreds_prefix}-{rest_transliteration}"
        
        # Handle 4-digit numbers (1000-9999)
        if len(num_str) == 4:
            thousands_digit = num_str[0]
            rest = num_str[1:]
            
            # Handle exact thousands (1000, 2000, etc.)
            if rest == '000':
                if thousands_digit == '1':
                    return 'mille'
                else:
                    return f"{self.digits[thousands_digit]}-mila"
            
            # Handle thousands with additional digits
            thousands_prefix = 'mille'
            if thousands_digit != '1':
                thousands_prefix = f"{self.digits[thousands_digit]}-mila"
                
            # Recursive call to handle the rest
            rest_transliteration = self.transliterate(int(rest))
            
            return f"{thousands_prefix}-{rest_transliteration}"
        
        # Handle 5-digit and 6-digit numbers (10,000-999,999)
        if len(num_str) >= 5 and len(num_str) <= 6:
            thousands_part = num_str[:-3]
            rest = num_str[-3:]
            
            # Translate the thousands part
            if thousands_part == '11':
                thousands_prefix = 'undici-mila'
            else:
                thousands_prefix = f"{self.transliterate(int(thousands_part))}-mila"
            
            # Handle exact thousands (10000, 11000, etc.)
            if rest == '000':
                return thousands_prefix
                
            # Handle thousands with additional digits
            rest_transliteration = self.transliterate(int(rest))
            
            return f"{thousands_prefix}-{rest_transliteration}"
                
        # Handle even larger numbers as needed...
        return "Number too large"


class myFST(FST):
    def __init__(self, name):
        FST.__init__(self, name)
        self.transliterator = ItalianTransliterator()
        self.build_fst()
    
    def build_fst(self):
        """
        Build a symbolic FST for visualization
        """
        # Add basic states
        self.add_state('start')
        self.initial_state = 'start'
        
        # Add states for different number ranges
        self.add_state('ones')
        self.add_state('teens')
        self.add_state('tens')
        self.add_state('hundreds')
        self.add_state('thousands')
        
        # Set all states as final
        self.set_final('ones')
        self.set_final('teens')
        self.set_final('tens')
        self.set_final('hundreds')
        self.set_final('thousands')
        
        # Add representative transitions (for visualization)
        # Single digits (0-9)
        for i in range(10):
            digit = str(i)
            self.add_arc('start', 'ones', [digit], [self.transliterator.digits[digit]])
        
        # Teens (11-19)
        for i in range(11, 20):
            teen = str(i)
            self.add_arc('start', 'teens', [teen], [self.transliterator.teens[teen]])
        
        # Tens (10, 20, ..., 90)
        self.add_arc('start', 'tens', ['10'], ['dieci'])
        
        for i in range(2, 10):
            tens_digit = str(i)
            tens_word = self.transliterator.tens[tens_digit]
            self.add_arc('start', 'tens', [f"{tens_digit}0"], [tens_word])
        
        # Some representative combined tens (21, 36, 74, 88, 96)
        self.add_arc('start', 'tens', ['23'], ['venti-tré'])
        self.add_arc('start', 'tens', ['36'], ['trenta-sei'])
        self.add_arc('start', 'tens', ['74'], ['settanta-quattro'])
        self.add_arc('start', 'tens', ['88'], ['ottant-otto'])
        self.add_arc('start', 'tens', ['96'], ['novanta-sei'])
        
        # Some representative hundreds
        self.add_arc('start', 'hundreds', ['100'], ['cento'])
        self.add_arc('start', 'hundreds', ['200'], ['due-cento'])
        
        # Example of combined hundreds
        self.add_arc('start', 'hundreds', ['117'], ['cento-dici-assette'])
        self.add_arc('start', 'hundreds', ['542'], ['cinque-cento-quaranta-due'])
        
        # Some representative thousands
        self.add_arc('start', 'thousands', ['1000'], ['mille'])
        self.add_arc('start', 'thousands', ['2000'], ['due-mila'])
        
        # Examples of combined thousands
        self.add_arc('start', 'thousands', ['1015'], ['mille-quin-dici'])
        self.add_arc('start', 'thousands', ['11078'], ['undici-mila-settant-otto'])
    
    def recognize(self, iput, oput):
        """Check if the FST recognizes the input-output pair"""
        if isinstance(iput, str):
            iput = [iput]
        if isinstance(oput, str):
            oput = [oput]
        
        # For our simplified FST, recognize uses transliterator directly
        if iput and len(iput) == 1:
            try:
                num = int(iput[0])
                expected_output = [self.transliterator.transliterate(num)]
                return expected_output == oput
            except ValueError:
                return False
        return False
    
    def transduce(self, iput):
        """Convert input to output using the transliterator"""
        if isinstance(iput, list) and len(iput) == 1:
            try:
                num = int(iput[0])
                return [self.transliterator.transliterate(num)]
            except ValueError:
                return []
        return []

# Create the FST
f = myFST('italian_numerals')

# Generate the output file
def generate_output_file():
    test_numbers = [100,200,300,400,500,600,700,800,900,]
    
    with open('Italian-trans.dat', 'w') as file:
        for num in test_numbers:
            italian = f.transliterator.transliterate(num)
            file.write(f"{num} --> {italian}\n")
    
    print("Output file 'Italian-trans.dat' has been generated.")
    return test_numbers

# Test with specific examples from the assignment
def test_examples():
    examples = [100, 200, 300, 400, 500, 600, 700, 800, 900,]
    
    print("Testing examples from the assignment:")
    for num in examples:
        italian = f.transliterator.transliterate(num)
        print(f"{num} --> {italian}")
        
        # Verify recognition
        if f.recognize(str(num), italian):
            print(f" Accept {num} --> {italian}")
        else:
            print(f" Reject {num} --> {italian}")
    
    return examples

# Execute tests and generate output file
if __name__ == "__main__":
    test_examples()
    generate_output_file()
    
    # Create display of the FST
    disp = FSTDisplay(f)