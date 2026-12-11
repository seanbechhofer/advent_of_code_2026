import sys
import logging
import argparse


class Greater:
    def __init__(self, check):
        self.check = check

    def __str__(self):
        return f"if > {self.check}"

    def evaluate(self, value):
        return value > self.check
    
class Less:
    def __init__(self, check):
        self.check = check

    def __str__(self):
        return f"if < {self.check}"

    def evaluate(self, value):
        return value < self.check

class Instruction:
    def __init__(self,operand,condition=None):
        self.operand = operand
        self.condition = condition
        pass

    def evaluate(self, acc):
        pass
    
class Add(Instruction):
    def __str__(self):
        return f"Add({self.operand}) {self.condition}"

    def evaluate(self, acc):
        if (self.condition):
            if self.condition.evaluate(acc):
                return acc + self.operand
            else:
                return acc
        else:
            return acc + self.operand
class Subtract(Instruction):
    def __str__(self):
        return f"Subtract({self.operand}) {self.condition}"

    def evaluate(self, acc):
        if (self.condition):
            if self.condition.evaluate(acc):
                return self.operand - acc
            else:
                return acc
        else:
            return self.operand - acc

class Problem:

    def run_program(self, initial):
        acc = initial
        logging.debug(f"RUNNING PROGRAM\n")
        for instruction in self.program:
            logging.debug(f"")
            logging.debug(f"  Pre: {acc}")
            logging.debug(f"  Evaluating: {instruction}")
            acc = instruction.evaluate(acc)
            logging.debug(f"  Post: {acc}")
        return acc
        
    def __init__(self, stuff):
        self.program = []
        for line in stuff:
            tokens = line.split(' ')
            if tokens[3] == '+':
                if len(tokens) > 5:
                    if tokens[7] == '<':
                        # Add Conditional Less
                        condition = Less(int(tokens[8]))
                        self.program.append(Add(int(tokens[4]), condition))
                    elif tokens[7] == '>':
                        # Add Conditional More
                        condition = Greater(int(tokens[8]))
                        self.program.append(Add(int(tokens[4]), condition))
                    else:
                        raise RunTimeError(f"Parse Error: {line}")
                else:
                    self.program.append(Add(int(tokens[4])))
            elif tokens[3] == '-':
                if len(tokens) > 5:
                    if tokens[7] == '<':
                        # Subtract Conditional Less
                        condition = Less(int(tokens[8]))
                        self.program.append(Subtract(int(tokens[2]), condition))
                    elif tokens[7] == '>':
                        # Subtract Conditional More
                        condition = Greater(int(tokens[8]))
                        self.program.append(Subtract(int(tokens[2]), condition))
                    else:
                        raise RunTimeError(f"Parse Error: {line}")
                else:
                    # Subtract
                    self.program.append(Subtract(int(tokens[2])))
            else:
                raise RunTimeError(f"Parse Error: {line}")
        for i in self.program:
            logging.debug(i)

    def compute_1(self):
        output = [self.run_program(2026)]
        return output

    def compute_2(self):
        output = ["Not implemented"]
        return output
    
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--logging", help="logging level", default="warning")

    args = parser.parse_args()
    logging.basicConfig( level=args.logging.upper() )
    logging.info( 'Logging now setup.' )

    stuff = []
    for i in sys.stdin:
        stuff.append(i.strip())
    p = Problem(stuff)
    result = p.compute_1()
    for r in result:
        print(f"Part 1: {r}")
    result = p.compute_2()
    for r in result:
        print(f"Part 2: {r}")

if __name__=="__main__":
    main()
