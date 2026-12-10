import sys
import logging
import argparse

class At:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"@ {self.x},{self.y}"

class Offset:
    def __init__(self, x, y, other):
        self.x = x
        self.y = y
        self.other = other

    def __repr__(self):
        return f"{self.x},{self.y} from {self.other}"

class Between:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def __repr__(self):
        return f"between {self.first},{self.second}"
        
class Problem:

    def __init__(self, stuff):
        self.specifications = {}
        self.dependencies = {}
        self.locations = {}
        for thing in stuff:
            bits = thing.split(' ')
            logging.debug(bits)
            name = bits[0]
            if name not in self.dependencies:
                self.dependencies[name] = []
            if bits[2] == 'at':
                x,y = bits[3].split(',')
                self.specifications[name] = (At(int(x),int(y)))
            elif bits[3] == 'from':
                x,y = bits[2].split(',')
                self.specifications[name] = (Offset(int(x),int(y),bits[4]))
                self.dependencies[name].append(bits[4])
            elif bits[2] == 'between':
                self.specifications[name] = (Between(bits[3],bits[5]))
                self.dependencies[name].append(bits[3])
                self.dependencies[name].append(bits[5])
            else:
                raise RuntimeError("Unrecognised specification")

    def dfs_recursive(self, name):
        self.dependency_list.insert(0,name)  
        for child in self.dependencies[name]: 
            if child not in self.dependency_list:
                self.dfs_recursive(child)

    def calculate_location(self, name):
        spec = self.specifications[name]
        logging.debug(f"SPEC: {spec}")
        if isinstance(spec, At):
            self.locations[name] = (spec.x,spec.y)
        elif isinstance(spec, Offset):
            self.locations[name] = (self.locations[spec.other][0] + spec.x,
                                    self.locations[spec.other][1] + spec.y)
        elif isinstance(spec, Between):
            x = int((self.locations[spec.first][0] +                       
                 self.locations[spec.second][0])/2)
            y = int((self.locations[spec.first][1] +                       
                 self.locations[spec.second][1])/2)                        
            self.locations[name] = (x,y)
        else:
            raise RuntimeError("Unrecognised specification")

    def compute_1(self):
        logging.debug(self.specifications)
        logging.debug(self.dependencies)
        self.dependency_list = []
        # Build dependency list using DFS
        self.dfs_recursive('SHOVEL')
        logging.debug(f"{self.dependency_list}")
        # Calculate locations
        for name in self.dependency_list:
            self.calculate_location(name)
        logging.debug(f"{self.locations}")
        output = [self.locations['SHOVEL']]
        return output

    def compute_2(self):
        logging.debug(self.specifications)
        logging.debug(self.dependencies)
        self.dependency_list = []
        # Build dependency list using DFS
        self.dfs_recursive('SHOVEL')
        logging.debug(f"{self.dependency_list}")
        # Calculate locations
        for name in self.dependency_list:
            self.calculate_location(name)
        logging.debug(f"{self.locations}")
        min_x = 1000000
        min_y = 1000000
        max_x = 0
        max_y = 0
        total_x = 0
        total_y = 0
        count = 0
        for n, l in self.locations.items():
            logging.debug(f"{n}, {l}")
            min_x = min(min_x, l[0])
            max_x = max(max_x, l[0])
            min_y = min(min_y, l[1])
            max_y = max(max_y, l[1])
#        logging.debug(f"{min_x}, {min_y} : {max_x}, {max_y}")

        grid = []
        for i in range(0,101):
            line = [' '] * 101
            grid.append(line)

        for n, l in self.locations.items():
            x = int((l[0] - min_x) * 100 / (max_x-min_x))
            y = int((l[1] - min_y) * 100 / (max_y-min_y))
            print(f"{x},{y}")
            grid[x][y] = '*'
#        logging.debug(f"{min_x}, {min_y} : {max_x}, {max_y}")

            
        grid_str = ''
        for line in grid:
            line_str = '+'
            for c in line:
                line_str = line_str + c
            line_str = line_str + '+'
            grid_str = grid_str + ("\n" + line_str)
        print(grid_str)
                
                
                

        logging.debug(grid)

        return ["Not Yet"]
    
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
