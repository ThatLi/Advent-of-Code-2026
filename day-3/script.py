"""
The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times 
that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

#.###
.##.#
##.##
.#.#.
.##.#

This map contains 30 squares:

#####
#####
#####
#####
#####
"""

# naive solution -> recursion?
# recurse from size 2x2 square until size nxn of the nxm input rectangle (assume board is not a square)

# read input into a matrix 
# take n = min of width and length (size of outer col array vs row array)
# accessing entry row, col = mat[row][col]
# loop from size 2 -> n
# for each row and col loop (look at the smaller one) each loop i -> n: 
# mat[i][i] && mat[i - size - 1][i] && mat[i][i - size - 1] && mat[i - size - 1][i - size - 1]

mat = []
width = 0
count = 0

def check(i: int, j: int, size: int) -> bool:
    return (mat[i][j] == '#' and mat[i - (size - 1)][j] == '#'
            and mat[i][j - (size - 1)] == '#' and mat[i - (size - 1)][j - (size - 1)] == '#')

def display(i: int, j: int, size: int) -> None:
    mat[i][j] = '✅'
    mat[i - (size - 1)][j] = '✅' 
    mat[i][j - (size - 1)] = '✅' 
    mat[i - (size - 1)][j - (size - 1)] = '✅'
    for str in mat:
        print(str)
    mat[i][j] = '#'
    mat[i - (size - 1)][j] = '#' 
    mat[i][j - (size - 1)] = '#' 
    mat[i - (size - 1)][j - (size - 1)] = '#'
    print("----------------------------------")

# part 2
def check_corners(i: int, j: int, size: int, offset: int) -> bool:
    return (mat[i][j - offset] == '#' and mat[i - (size - 1) + offset][j] == '#'
            and mat[i - offset][j - (size - 1)] == '#' and mat[i - (size - 1)][j - (size - 1) + offset] == '#')

def display_corners(i: int, j: int, size: int, offset: int) -> None:
    mat[i][j - offset] = '✅' 
    mat[i - (size - 1) + offset][j] = '✅'
    mat[i - offset][j - (size - 1)] = '✅'
    mat[i - (size - 1)][j - (size - 1) + offset] = '✅'
    for str in mat:
            print(str)
    mat[i][j - offset] = '#' 
    mat[i - (size - 1) + offset][j] = '#'
    mat[i - offset][j - (size - 1)] = '#'
    mat[i - (size - 1)][j - (size - 1) + offset] = '#'
    print("----------------------------------")

def check_rotated_squares(i: int, j: int, size: int) -> int:
    count = 0
    for k in range(0, size - 1):
        if check_corners(i, j, size, k):
            # display_corners(i, j, size, k)
            count += 1
    return count

with open("day-3/input.txt") as f:
    for line in f:
        mat.append(list(line.strip()))

width = min(len(mat), len(mat[0]))

for size in range(2, width + 1):
    for i in range(size - 1, width):
        for j in range(size - 1, width):
            # part 1
            # if check(i, j, size):
            #     # print("i:", i, "j:", j, "size", size)
            #     # display(i, j, size)
            #     count += 1

            # part 2
            rotated_squares = check_rotated_squares(i, j, size)
            if rotated_squares > 0:
                # print("i:", i, "j:", j, "size", size)
                # display(i, j, size)
                count += rotated_squares

print(count)
# print(mat)
# print(width)