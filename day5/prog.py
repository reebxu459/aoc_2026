buttons = [b[1:-1] for b in open('input.txt').read().strip().split()]

class Display:
    def __init__(self, value):
        self.value = str(value)

    def apply_operation(self, operation: str):
        if operation == 'oct': self.octal()
        elif operation == 'bksp': self.bksp()
        elif '->' in operation:
            op = operation.split('->')
            self.replace_digit(op[0], op[1])
        elif operation[0] == '/': self.divide_digit(operation[1:])
        elif operation[0] == '*': self.multiply_digit(operation[1:])
        else: self.append_digit(operation)

    def append_digit(self, A: str):
        self.value = A if self.value == '0' else self.value + A

    def multiply_digit(self, A: str):
        self.value = str(int(self.value) * int(A))

    def divide_digit(self, A: str):
        self.value = str(int(self.value) // int(A))

    def replace_digit(self, A: str, B: str):
        self.value = self.value.replace(A, B)

    def octal(self):
        self.value = f'{int(self.value):o}'
    
    def bksp(self):
        self.value = self.value[:-1] if len(self.value) > 1 else '0'

def part_1():
    possible_numbers = set([0])
    for _ in range(3):
        new_nums = set()
        for button in buttons:
            for num in possible_numbers:
                display = Display(num)
                display.apply_operation(button)
                new_nums.add(int(display.value))
        possible_numbers.update(new_nums)
    
    return sum(possible_numbers)


def part_2():
    possible_numbers = set([0])
    copy_possible_numbers = possible_numbers.copy()
    while True:
        new_nums = set()
        for button in buttons:
            for num in possible_numbers:
                display = Display(num)
                display.apply_operation(button)
                if len(display.value) > 4: continue
                new_nums.add(int(display.value))
        possible_numbers.update(new_nums)
        if possible_numbers == copy_possible_numbers: break
        copy_possible_numbers = possible_numbers.copy()
    
    return sum(possible_numbers)


print(part_1())
print(part_2())
