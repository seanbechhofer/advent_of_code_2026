import sys
import logging
import argparse

LEFT_IN = set(['F','L','-'])
RIGHT_IN = set(['7','J','-'])
UP_IN = set(['7','F','|'])
DOWN_IN = set(['J','L','|'])

class Problem:

    def __init__(self, stuff):
        self.pcb = []
        for line in stuff:
            self.pcb.append(list(line))
        logging.debug(self.pcb[0])
        self.cost = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13
        }

    def tile_print_cost(self, x, y):
        try:
            return (1 + x + (1000 * y)) * self.cost[self.pcb[x][y]]
        except KeyError:
            return 0

    def print_cost(self):
        result = 0
        for x in range(0,len(self.pcb)):
            for y in range(0,len(self.pcb[0])):
                result = result + self.tile_print_cost(x,y)
        return result
    
    def __repr__(self):
        stuff = ''
        for line in self.pcb:
            for c in line:
                stuff = stuff + c
            stuff = stuff + ('\n')
        return stuff


    def check_and_fill(self, x, y):
        # If it's two known ones, then set. 
        logging.debug(f"{x},{y},{self.pcb[x][y]}")
        me = self.pcb[x][y]
        if me != '.':
            return False
        left = False
        right = False
        up = False
        down = False
        left_neighbour = '#'
        right_neighbour = '#'
        up_neighbour = '#'
        down_neighbour = '#'
        
        if y != 0:
            left_neighbour = self.pcb[x][y-1]
        if y < len(self.pcb[x])-1:
            right_neighbour = self.pcb[x][y+1]
        if x != 0:
            up_neighbour = self.pcb[x-1][y]
        if x < len(self.pcb)-1:
            down_neighbour = self.pcb[x+1][y]
        if ((left_neighbour in LEFT_IN) and
                (right_neighbour in RIGHT_IN)):
            self.pcb[x][y] = '-'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        if ((left_neighbour in LEFT_IN) and
                (down_neighbour in DOWN_IN)):
            self.pcb[x][y] = '7'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        if ((left_neighbour in LEFT_IN) and
                (up_neighbour in UP_IN)):
            self.pcb[x][y] = 'J'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        if ((right_neighbour in RIGHT_IN) and
                (up_neighbour in UP_IN)):
            self.pcb[x][y] = 'L'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        if ((right_neighbour in RIGHT_IN) and
                (down_neighbour in DOWN_IN)):
            self.pcb[x][y] = 'F'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        if ((up_neighbour in UP_IN) and
                (down_neighbour in DOWN_IN)):
            self.pcb[x][y] = '|'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
            
        logging.debug(f"Left: {left_neighbour}")
        left = (left_neighbour == 'F' or
                    left_neighbour == 'L' or
                    left_neighbour == '-' or
                    left_neighbour == '.')
        logging.debug(f"Right: {right_neighbour}")
        right = (right_neighbour == '7' or
                    right_neighbour == 'J' or
                    right_neighbour == '-' or
                    right_neighbour == '.')
        logging.debug(f"Up: {up_neighbour}")
        up = (up_neighbour == 'F' or
                    up_neighbour == '7' or
                    up_neighbour == '|' or
                    up_neighbour == '.')
        logging.debug(f"Down: {down_neighbour}")
        down = (down_neighbour == 'L' or
                    down_neighbour == 'J' or
                    down_neighbour == '|' or
                    down_neighbour == '.') 
        logging.debug(f"  {left},{up},{right},{down}")
        if ((left + up + right + down) == 2):
            logging.debug(f"  YES!")
            if (left and right):
                self.pcb[x][y] = '-'
            if (left and up):
                self.pcb[x][y] = 'J'
            if (left and down):
                self.pcb[x][y] = '7'
            if (right and up):
                self.pcb[x][y] = 'L'
            if (right and down):
                self.pcb[x][y] = 'F'
            if (down and up):
                self.pcb[x][y] = '|'
            logging.debug(f"  Set to: {self.pcb[x][y]}")
            return True
        return False
        
    def compute_1(self):
        logging.debug(f"\n{self}")
        unknowns = []
        for (x,y) in [(a,b) for a in range(0,len(self.pcb)) for b in range(0,len(self.pcb[0]))]:
            if self.pcb[x][y] == '.':
                unknowns.append((x,y))
        logging.debug(f"{unknowns}")
        carry_on = True
        while carry_on:
            carry_on = False
            unknowns_copy = unknowns.copy()
            for u in unknowns_copy:
                logging.debug(f"Checking: {u}")
                if self.check_and_fill(u[0],u[1]):
                    carry_on = True
                    unknowns.remove(u)
        logging.debug(f"\n{self}")
        output = [self.print_cost()]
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
