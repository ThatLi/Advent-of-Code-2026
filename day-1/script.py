"""
You approach a group of Elves searching for the contraptions, gizmos, and apparatuses. They have had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they used to have a lot of apparatuses and gizmos and contraptions.

Maybe there's a faster way to find what they're looking for: identify the three most common IDs in the list. For example:

57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76

In this list, the three most common IDs are 76, 57, and 43. Surely, these are the IDs for the gizmos, contraptions, and apparatuses! (Multiplying these IDs together gives 186276.)

Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
"""

# open file and loop through each line
# keep a hashtable, if current element is not in table, add (k, 1), else, increment v by 1
# print result into a list, sort it, and take top 3 entries
# multiply the 3 values

hashtable = {}

with open("day-1/input.txt") as f:
    for id in f:
        trimmed_id = id.strip() # remove \n

        if trimmed_id not in hashtable:
            hashtable[trimmed_id] = 1
        else:
            hashtable[trimmed_id] += 1

res = hashtable.items()
sorted_res = sorted(res, key=lambda ele: ele[1], reverse=True)
top_three_res = sorted_res[:3]

multiplied_result = 1
for entry in top_three_res:
    multiplied_result *= int(entry[0])

print(top_three_res)
print(multiplied_result) # part 1 answer

# part 2
bottom_three_res = sorted_res[-3:]
multiplied_result_again = 1
for entry in bottom_three_res:
    multiplied_result_again *= int(entry[0])

print(bottom_three_res)
print(multiplied_result_again) # part 2 answer
