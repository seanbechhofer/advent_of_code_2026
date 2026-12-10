import sys
import logging
import argparse

class Problem:

    def __init__(self, stuff):
        self.seed = stuff[0][6:]
        self.start = int(stuff[1][16:])
        self.length = int(stuff[2][17:])
        logging.debug(f"{self.seed},{self.start},{self.length}")
        pass

    def compute_1(self):
        self.generated = self.seed
        step = 1
        while len(self.generated) < self.start + self.length:
            logging.debug(f"STEP: {step}")
            extend = self.generated[step-1:2*step-1]
            logging.debug(f"EXTEND: {extend}")
            self.generated = self.generated + extend[::-1]
            logging.debug(f"GENERATED: {self.generated}")
            step = step + 1
        output = [self.generated[self.start-1:self.start-1+self.length]]
        return output

    def compute_2(self):
        output = ["Not Implemented"]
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
