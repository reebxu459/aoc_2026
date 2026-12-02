from collections import Counter

instruction_input = list(open('input.txt').read().strip())

WAYPOINTS_SNIPPET=list('roygbvroygbv')
WAYPOINTS_INDEX={'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}


def part_1(instructions):
    def distance_between(first, second):
        return (6 - WAYPOINTS_INDEX[first] + WAYPOINTS_INDEX[second]) % 6 if first != second else 6
    
    return sum(
        distance_between(cur_wp, next_wp) for cur_wp, next_wp in zip(['r']+instructions, instructions)
    )


def part_2(instructions):
    inst_ctr = Counter(instructions)
    wps = ['r']*inst_ctr['r'] + ['v']*inst_ctr['v'] + ['b']*inst_ctr['b'] + ['g']*inst_ctr['g'] + ['y']*inst_ctr['y'] + ['o']*inst_ctr['o']
    return part_1(wps)


print(part_1(instruction_input))
print(part_2(instruction_input))
