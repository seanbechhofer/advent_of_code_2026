import sys
import logging
import argparse
import itertools

class Problem:

    def __init__(self, input):
        self.colours = ['r','o','y','g','b','v']
        self.patterns = input
        self.big_pattern = ""
        for p in self.patterns:
            self.big_pattern = self.big_pattern + p
        pass

    def matches(self, pattern, candidate):
        # Returns true of the candidate will generate the pattern
        i = 0
        j = 0
        while i < len(pattern):
            if ((pattern[i] == '?') or (pattern[i] == candidate[j])):
                i = i + 1
                j = (j + 1) % len(candidate)
            else:
                return False
        return True

    def generate_candidates(self,chars,length):
        candidates = chars.copy()
        i = 1
        while (i < length):
            new_candidates = []
            for c in chars:
                new_candidates = new_candidates + [c + cand for cand in candidates]
            candidates = candidates + new_candidates
            i = i + 1
        return candidates

    def compute_1(self):
        output = []
        cumulative_length = 0
        for pattern in self.patterns:
            logging.debug(pattern)
            # get the characters
            chars = sorted(list(set(pattern)))
            logging.debug(chars)
            if '?' in chars:
                chars.remove('?')
            if (len(chars) == 0):
                cumulative_length = cumulative_length + 1
            logging.debug(chars)

            candidates = self.generate_candidates(chars, len(pattern))
            for candidate in candidates:
                if self.matches(pattern, candidate):
                    logging.debug(f"{pattern}, {candidate}, {self.matches(pattern, candidate)}")
                    cumulative_length = cumulative_length + len(candidate)
                    break
        return [cumulative_length]


    def search(self):
        # Assumes first character is set!
        frontier = [self.big_pattern[0]]
        pattern_index = 1
        while pattern_index < len(self.big_pattern):
#            logging.debug(f"Frontier: {frontier}")
            for candidate in frontier:
                if self.matches(self.big_pattern, candidate):
                    return candidate
            if self.big_pattern[pattern_index] != '?':
                new_frontier = [f + self.big_pattern[pattern_index] for f in frontier]
                frontier = new_frontier
            else:
                old_frontier = frontier.copy()
                frontier = []
                for col in self.colours:
                    frontier = frontier + [f + col for f in old_frontier]
            pattern_index = pattern_index + 1
            logging.debug(f"Frontier Size: {len(frontier)}")
            logging.debug(f"Frontier: {frontier[0:5]}")
            logging.debug(f"Pattern_index: {pattern_index}")
        return None

    def solution_can_be_length(self, length):
        logging.debug(f"solution_can_be_length: {length}")
        chunks = int(len(self.big_pattern) / length)
        logging.debug(f"Chunks: {chunks}")
        for offset in range(0, length):
            char = None
            for chunk in range(0, chunks):
                logging.debug(f"{(chunk * length) + offset}")
                # Check for out of bounds?
                new_char = self.big_pattern[(chunk * length) + offset]
                if (not char):
                    if new_char != '?':
                        # First real char we encounter
                        char = new_char
                else:
                    # Char has been set, check that it matches or is ?.
                    if new_char != char and new_char != '?':
                        return False
        return True
        
    def compute_2(self):
        logging.debug(f"Big Pattern: {self.big_pattern} {len(self.big_pattern)}")
        for length in range(1,len(self.big_pattern)):
            if self.solution_can_be_length(length):
                return [length]
        return [len(self.big_pattern)]
    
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
