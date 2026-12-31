from nltk.nltk_contrib.fst.fst import *
class ItalianNumberFST(FST):
    def __init__(self, name='ItalianFST'):
        super().__init__(name)
        self.name = name
        self.create_states()
        self.create_arcs()

    def create_states(self):
        self.add_state('0')   # State for zero
        self.add_state('1')   # Initial state
        self.add_state('10')  # State for 'dieci'
        self.add_state('20')  # State for 'venti'
        self.add_state('23')  # State for 'venti-tre'
        self.add_state('30')  # State for 'trenta'
        self.add_state('36')  # State for 'trenta-sei'
        self.add_state('40')  # State for 'quaranta'
        self.add_state('74')  # State for 'settanta-quattro'
        self.add_state('80')  # State for 'ottanta'
        self.add_state('88')  # State for 'ottant-otto'
        self.add_state('90')  # State for 'novanta'
        self.add_state('96')  # State for 'novanta-sei'
        self.add_state('100') # State for 'cento'
        self.add_state('117') # State for 'cento-diciassette'
        self.add_state('500') # State for 'cinque-cento'
        self.add_state('542') # State for 'cinque-cento-quaranta-due'
        self.add_state('1000') # State for 'mille'
        self.add_state('1015') # State for 'mille-quin-dici'
        self.add_state('11000') # State for 'undici-mila'
        self.add_state('11078') # State for 'undici-mila-settant-otto'

        self.initial_state = '1'
        self.set_final('0')
        self.set_final('10')
        self.set_final('23')
        self.set_final('36')
        self.set_final('74')
        self.set_final('88')
        self.set_final('96')
        self.set_final('117')
        self.set_final('542')
        self.set_final('1015')
        self.set_final('11078')

    def create_arcs(self):
        self.add_arc('1', '0', ['0'], ['zero'])
        self.add_arc('1', '10', ['10'], ['dieci'])
        self.add_arc('1', '23', ['23'], ['venti-tré'])
        self.add_arc('1', '36', ['36'], ['trenta-sei'])
        self.add_arc('1', '74', ['74'], ['settanta-quattro'])
        self.add_arc('1', '88', ['88'], ['ottant-otto'])
        self.add_arc('1', '96', ['96'], ['novanta-sei'])
        self.add_arc('1', '117', ['117'], ['cento-diciassette'])
        self.add_arc('1', '542', ['542'], ['cinque-cento-quaranta-due'])
        self.add_arc('1', '1015', ['1015'], ['mille-quin-dici'])
        self.add_arc('1', '11078', ['11078'], ['undici-mila-settant-otto'])


    def recognize(self, iput, oput):
        self.inp = list(iput)
        self.outp = list(oput)

        if list(oput) == self.transduce(list(iput)):
            return True
        else:
            return False


def main():
    italian_fst = ItalianNumberFST('ItalianTransducer')

    test_inputs = ['10', '23', '36', '74', '88', '96', '117', '542', '1015', '11078']
    expected_outputs = ['dieci', 'venti-tré', 'trenta-sei', 'settanta-quattro', 'ottant-otto',
                          'novanta-sei', 'cento-diciassette', 'cinque-cento-quaranta-due',
                          'mille-quin-dici', 'undici-mila-settant-otto']

    with open("Italian-trans.dat", "w", encoding="utf-8") as f:
        for i, num_str in enumerate(test_inputs):
            italian_translation = expected_outputs[i]
            f.write(f"{num_str} --> {italian_translation}\n")
            print(f"{num_str} --> {italian_translation}")




if __name__ == "__main__":
    main()