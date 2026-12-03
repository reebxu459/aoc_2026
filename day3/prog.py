GRID = open('input.txt').read().strip().splitlines()
M, N = len(GRID), len(GRID[0])

def part_1():
    return sum(
        1
        for r in range(M)
        for left in range(N)
        if GRID[r][left] == '#'
        for right in range(left+1, N)
        if GRID[r][right] == '#'
        if r+(right-left) < N and GRID[r+(right-left)][left] == GRID[r+(right-left)][right] == '#'
    )


def part_2():
    return sum (
        1
        for r in range(M)
        for topLeft in range(N)
        if GRID[r][topLeft] == '#'
        for r2 in range(r, M)
        for c2 in range(topLeft+1, N)
        if GRID[r2][c2] == '#'
        for potential_bottom_left_r, potential_bottom_left_c in [(r + c2 - topLeft, topLeft - (r2 - r))]
        for potential_bottom_right_r, potential_bottom_right_c in [(r2 + c2 - topLeft, c2 - (r2 - r))]
        if (
            potential_bottom_right_r < N and potential_bottom_left_c >= 0 
            and GRID[potential_bottom_left_r][potential_bottom_left_c] == '#'
            and GRID[potential_bottom_right_r][potential_bottom_right_c] == '#'
        )
    )


print(part_1())
print(part_2())
