"""
The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). 
The robot starts at a red waypoint. So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the 
very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel 
a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 
before it found the next red waypoint.

e.g. 'obbvb' = 

Starting at a red waypoint, what distance would the program cause the robot to travel?
"""
# the pattern is r-o-y-g-b-v-[repeat]
# r = 0, o = 1, y = 2, g = 3, b = 4, v = 5
# --> add 1 to each --> 1,2,3,4,5,6
# encoded into numbers
# find difference between current position and target
# if difference is positive, that is the distance travelled
# else if 0 or less, distance = total distance left + target -> 6 - current position + target

def part1():
    decoder = {'r' : 1, 'o' : 2, 'y' : 3, 'g' : 4, 'b' : 5, 'v' : 6}
    curr = 'r'
    res = 0

    with open("day-2/input.txt") as f:
        for line in f:
            for c in line:
                diff = decoder[c] - decoder[curr]
                # print(diff)

                if diff > 0:
                    # print("res:", res, "+", diff)
                    res += diff
                    
                else:
                    # print("res:", res, "+", (6 - decoder[curr]) + decoder[c])
                    res += 6 + diff

                curr = c

    print("Total distance travelled:", res)

# part 2
# order doesn't matter, maximize distance given the allowance
# not dp, question example is greedy
# greedy = for each color choose the one farthest away
# use the same function as A, except read input into dict, then from start until no more entry, choose greedily
# translate current color into number -> loop from top to bottom

steps = ['y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v', 'r']
lookup_steps = {'r' : 10, 'o' : 5, 'y' : 6, 'g' : 7, 'b' : 8, 'v' : 9}
decoder = {'r' : 1, 'o' : 2, 'y' : 3, 'g' : 4, 'b' : 5, 'v' : 6}
hashtable = {}
curr = 'r'
steps_size = 0
res = 0

with open("day-2/input.txt") as f:
    for line in f:
        for c in line:
            if c not in hashtable:
                hashtable[c] = 1

            else:
                hashtable[c] += 1
            steps_size += 1

    print(steps_size)

    # start counting
    for i in range(steps_size):
        step_idx = lookup_steps[curr]
        for j in range(6):
            step = steps[step_idx]
            if step not in hashtable:
                step_idx -= 1
                continue

            if hashtable[step] > 0:
                hashtable[step] -= 1
                diff = decoder[step] - decoder[curr]
                if diff > 0:
                    # print("res:", res, "+", diff)
                    res += diff
                    
                else:
                    # print("res:", res, "+", 6 + diff)
                    res += 6 + diff

                curr = step
                break

            step_idx -= 1 # should never get below 0

            if step_idx == 0:
                print("something is wrong")
                break
        # print("curr:", curr, "res:", res)

print("Total distance travelled:", res)
