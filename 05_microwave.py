import sys
import logging
import argparse
import itertools

class Operation:
    def name(self):
        return "Operation"

    def evaluate(value):
        pass

class AppendOperation(Operation):
    def __init__(self, operand):
        self.operand = operand

    def __str__(self):
        return f"[{self.operand}]"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Append"

    def evaluate(self, value):
        return (value * 10) + self.operand
       
class MultiplyOperation(Operation):
    def __init__(self, operand):
        self.operand = operand

    def __str__(self):
        return f"[*{self.operand}]"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Multiply"

    def evaluate(self, value):
        return (value * self.operand)

class DivideOperation(Operation):
    def __init__(self, operand):
        self.operand = operand

    def __str__(self):
        return f"[/{self.operand}]"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Divide"

    def evaluate(self, value):
        return int(value / self.operand)
        
class ReplaceOperation(Operation):
    def __init__(self, operand1, operand2):
        self.operand1 = operand1
        self.operand2 = operand2

    def __str__(self):
        return f"[{self.operand1}->{self.operand2}]"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Replace"

    def evaluate(self, value):
        return int(str(value).replace(str(self.operand1),str(self.operand2)))

        
class OctOperation(Operation):
    def __init__(self):
        pass

    def __str__(self):
        return f"oct"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Oct"

    def evaluate(self, value):
        return int(str(oct(value))[2:])

class BkspOperation(Operation):
    def __init__(self):
        pass
        
    def __str__(self):
        return f"bksp"

    def __repr__(self):
        return self.__str__()

    def name(self):
        return "Bksp"

    def evaluate(self, value):
        if value < 10:
            return 0
        else:
            return int(value/10)

class Problem:
    def operation_sequences(self):
        # One op sequences
        one_sequences = [[o] for o in self.operations]
        # Two op seequences
        two_sequences = []
        for o in self.operations:
            for s in one_sequences:
                two_sequences.append([o]+s)
        # Three op sequences
        three_sequences = []
        for o in self.operations:
            for s in two_sequences:
                three_sequences.append([o]+s)
        return [] + one_sequences + two_sequences + three_sequences

    def __init__(self, specification):
        self.operations = []
        buttons = specification.split(' ')
        for button in buttons:
            logging.debug(button)
            op = button[1:-1]
            logging.debug(op)
            if op[0] == '/':
                operand = int(op[1:])
                logging.debug(f"Adding: Divide {operand}")
                self.operations.append(DivideOperation(operand))
            elif op[0] == '*':
                operand = int(op[1:])
                logging.debug(f"Adding: Multiply {operand}")
                self.operations.append(MultiplyOperation(operand))
            elif op[0] == 'o':
                logging.debug(f"Adding: Oct")
                self.operations.append(OctOperation())
            elif op[0] == 'b':
                logging.debug(f"Adding: Bksp")
                self.operations.append(BkspOperation())
            elif '>' in op:
                x = op.find('->')
                a = int(op[0:x])
                b = int(op[x+2:])
                logging.debug(f"Adding: Replace {a} {b}")
                self.operations.append(ReplaceOperation(a,b))
            else:
                operand = int(op)
                logging.debug(f"Adding: Append {operand}")
                self.operations.append(AppendOperation(operand))
                
        logging.debug(self.operations)

    def calculate_possibles(self):
        values = set()
        values.add(0)
        while True:
            new_values = set()
            for value in values:
                new_values.add(value)
                for op in self.operations:
                    new_value = op.evaluate(value)
                    if new_value <= 9999:
                        new_values.add(new_value)
            if len(new_values) == len(values):
                return sorted(list(values))
            else:
                logging.debug(f"Values: {values}")
                logging.debug(f"New Values: {new_values}")
                logging.debug(f"Sum: {sum(new_values)}")
                values = new_values
        return []

    def apply_sequence(self,value,sequence):
        result = value
        logging.debug(f"Sequence: {sequence}")
        for op in sequence:
            logging.debug(f"{op}")
            result = op.evaluate(result)
        logging.debug(f"Result: {result}")
        return result

    def compute_1(self):
        value = 0
        values = set()
        for ops in self.operation_sequences():
            values.add(self.apply_sequence(0,ops))
        return [sum(list(values))]

    def compute_2(self):
        return [sum(self.calculate_possibles())]
    
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--logging", help="logging level", default="warning")

    args = parser.parse_args()
    logging.basicConfig( level=args.logging.upper() )
    logging.info( 'Logging now setup.' )

    stuff = []
    for i in sys.stdin:
        stuff.append(i.strip())
    p = Problem(stuff[0])
    result = p.compute_1()
    for r in result:
        print(f"Part 1: {r}")
    result = p.compute_2()
    for r in result:
        print(f"Part 2: {r}")

if __name__=="__main__":
    main()
