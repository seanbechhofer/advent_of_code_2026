import sys
import logging
import argparse

class Problem:

    def __init__(self):
        pass

    def parse_forest(self,input):
        self.forest = []
        for l in input:
            line = l.strip()
            self.forest.append([(1 if c == '#' else 0) for c in line])
        logging.debug(self.forest)

    def check_square(self,x,y,width):
        try:
            count = (self.forest[x][y]
                         + self.forest[x][y+width]
                         + self.forest[x+width][y] 
                         + self.forest[x+width][y+width])
            if (count==4):
                logging.debug(f"YES: {x},{y},{width}")
        except IndexError:
            return False
        return (count == 4)

    def check_rotated_square(self,x,y,width,rotation):
        try:
            # Can't rely on index error to catch negatives!!
            if ((x+width-rotation < 0) or
                    (x+width-(2*rotation) < 0) or
                    ((x-rotation) < 0)):
                 logging.debug(f"Out of bounds: {x},{y},{width},{rotation}")
                 return False
            count = (self.forest[x][y]
                         + self.forest[x+width-rotation][y+rotation]
                         + self.forest[x+width-(2*rotation)][y+width] 
                         + self.forest[x-rotation][y+width-rotation])
            if (count==4):
                logging.debug(f"YES: {x},{y},{width},{rotation}")
        except IndexError:
            logging.debug(f"Out of bounds: {x},{y},{width},{rotation}")
            return False
        return (count == 4)

    def compute_1(self):
        squares = 0
        for x in range(0,len(self.forest)):
            for y in range(0,len(self.forest[0])):
                logging.debug(f"{x},{y}")
                for w in range(1,len(self.forest)):
                    if self.check_square(x,y,w):
                       squares = squares + 1
                
        return [squares]

    def compute_2(self):
        squares = 0
        for x in range(0,len(self.forest)):
            for y in range(0,len(self.forest[0])):
                logging.debug(f"{x},{y}")
                for w in range(1,len(self.forest)):
                    for r in range(0,w):
                        if self.check_rotated_square(x,y,w,r):
                            squares = squares + 1
                
        return [squares]
    
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--logging", help="logging level", default="warning")

    args = parser.parse_args()
    logging.basicConfig( level=args.logging.upper() )
    logging.info( 'Logging now setup.' )

    p = Problem()
    p.parse_forest(sys.stdin)
    result = p.compute_1()
    for r in result:
        print(f"Part 1: {r}")
    result = p.compute_2()
    for r in result:
        print(f"Part 2: {r}")

if __name__=="__main__":
    main()
