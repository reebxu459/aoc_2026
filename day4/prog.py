import math
from collections import Counter

instructions = open('input.txt').read().strip().splitlines()

def seq_completes_inst(seq: str, inst: str) -> Bool:
    for i in range(len(seq)):
        remainder_group = set()
        for j in range((len(inst) // len(seq)) + 1):
            idx = i + j * len(seq)
            if idx >= len(inst): continue

            remainder_group.add(inst[idx])
        if len(remainder_group) == 1 or (len(remainder_group) == 2 and '?' in remainder_group):
            continue
        else: return False
    
    return True

def part_1():
    return sum(
        next(
            length
            for length in range(1, len(instruction)+1)
            if seq_completes_inst(instruction[:length], instruction)
        )
        for instruction in instructions
    )


def part_2():
    big_instruction = ''.join(instructions)
    return next(
        length
        for length in range(1, len(big_instruction)+1)
        if seq_completes_inst(big_instruction[:length], big_instruction)
    )

print(part_1())
print(part_2())
