import sys
import logging
import argparse

class Problem:

    def __init__(self):
        self.sequence = {
            'o': 1,
            'y': 2,
            'g': 3,
            'b': 4,
            'v': 5,
            'r': 6
            }

    def calculate_distance(self, instructions):
        distance = 0
        position = 'r'
        for char in instructions:
            # print(f"> {char}")
            step = (self.sequence[char] - self.sequence[position]) % 6
            if step == 0:
                step = 6
            position = char
            # print(f"{step} {position}")
            distance = distance + step
        return distance
    
    def compute_1(self, input):
        output = []
        for i in input:
            distance = 0
            position = 'r'
            instructions = i.strip()
            output.append(self.calculate_distance(instructions))
            logging.debug("---")
        return output

    def compute_2(self, input):
        output = []
        for i in input:
            counts = {}            
            distance = 0
            position = 'r'
            instructions = i.strip()
            for char in instructions:
                if char in counts:
                    counts[char] = counts[char] + 1
                else:
                    counts[char] = 1
            logging.debug(counts)
            rearranged = ''
            for char in ['r','v','b','g','y','o']:
                if char in counts:
                    rearranged = rearranged + char*counts[char]
            logging.debug(rearranged)
            output.append(self.calculate_distance(rearranged))
            logging.debug("---")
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
