import sys
import logging
import argparse

class Problem:

    def __init__(self):
        pass

    def compute_1(self, input):
        output = ["Not implemented"]
        for i in input:
            # Do something with the input
            pass
        return output

    def compute_2(self, input):
        output = ["Not implemented"]
        for i in input:
            # Do something with the input
            pass
        return output
    
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--logging", help="logging level", default="warning")

    args = parser.parse_args()
    logging.basicConfig( level=args.logging.upper() )
    logging.info( 'Logging now setup.' )

    p = Problem()
    stuff = []
    for i in sys.stdin:
        stuff.append(i.strip())
    result = p.compute_1(stuff)
    for r in result:
        print(f"Part 1: {r}")
    result = p.compute_2(stuff)
    for r in result:
        print(f"Part 2: {r}")

if __name__=="__main__":
    main()
