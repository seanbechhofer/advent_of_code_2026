import sys

class Problem:

    def __init__(self):
        pass

    def compute(self, input):
        ids = {}
        for i in input:
            idd = i.strip()
            if idd in ids:
                ids[idd] = ids[idd] + 1
            else:
                ids[idd] = 1
        # Top three for part one
        select_three = sorted([v for v in ids.values()])[-3:]
        # Bottom three for part two
        # select_three = sorted([v for v in ids.values()])[:3]
        select_three_ids = []
        for i in ids:
            if ids[i] in select_three:
                select_three_ids.append(i)
        return [int(select_three_ids[0])*int(select_three_ids[1])*int(select_three_ids[2])]

def main():
    p = Problem()
    result = p.compute(sys.stdin)
    for r in result:
        print(r)
    
if __name__=="__main__":
    main()
