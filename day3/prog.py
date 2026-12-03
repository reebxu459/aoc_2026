GRID = open('input.txt').read().strip().splitlines()
M, N = len(GRID), len(GRID[0])

def part_1():
    cnt = 0
    for r in range(M):
        for left in range(N):
            if GRID[r][left] == '#': # the top left tree
                for right in range(left+1, N):
                    if GRID[r][right] == '#': # the top right tree
                        # if they each have another tree down by the same distance
                        if r+(right-left) < N and GRID[r+(right-left)][left] == GRID[r+(right-left)][right] == '#':
                            cnt += 1
    return cnt


def part_2():
    cnt = 0

    sum(
        1 if (
            potential_bottom_right[0] < N and potential_bottom_left[1] >= 0 
            and GRID[potential_bottom_left[0]][potential_bottom_left[1]] == '#'
            and GRID[potential_bottom_right[0]][potential_bottom_right[1]] == '#'
        ) if 
    )

    for r in range(M):
        for topLeft in range(N):
            if GRID[r][topLeft] == '#': # the top left tree
                for r2 in range(r, M):
                    for c2 in range(topLeft+1, N):
                        if GRID[r2][c2] == '#': # the "top right" tree
                            potential_bottom_left = (
                                r + c2 - topLeft, 
                                topLeft - (r2 - r)
                            )
                            potential_bottom_right = (
                                r2 + c2 - topLeft, 
                                c2 - (r2 - r)
                            )
                            if (
                                potential_bottom_right[0] < N and potential_bottom_left[1] >= 0 
                                and GRID[potential_bottom_left[0]][potential_bottom_left[1]] == '#'
                                and GRID[potential_bottom_right[0]][potential_bottom_right[1]] == '#'
                            ):
                                cnt += 1
    return cnt

print(part_1())
print(part_2())
