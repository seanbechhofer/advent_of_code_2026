import sys
import logging
import argparse

class Problem:

    def __init__(self, stuff):
        pass

    def compute_1(self):
        output = ["Not implemented"]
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
