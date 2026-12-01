import sys

class Problem:

    def __init__(self):
        pass

    def compute(self, input):
        output = []
        for i in input:
            # Do something with the input
            output.append(i.strip())
        return output

def main():
    p = Problem()
    result = p.compute(sys.stdin)
    for r in result:
        print(r)
    
if __name__=="__main__":
    main()
