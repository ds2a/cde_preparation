# Create a list with numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Approach 1: Using loops
def segregate_with_loops(nums):
    odds = []
    evens = []
    for num in nums:
        if num % 2 == 0:
            evens.append(num)
        else:
            odds.append(num)
    return odds, evens

odds_loop, evens_loop = segregate_with_loops(numbers)
print("Approach 1 - Loops:")
print("Odds:", odds_loop)
print("Evens:", evens_loop)

# Approach 2: Using list comprehensions
odds_comp = [num for num in numbers if num % 2 != 0]
evens_comp = [num for num in numbers if num % 2 == 0]

print("\nApproach 2 - List Comprehensions:")
print("Odds:", odds_comp)
print("Evens:", evens_comp)

# Approach 3: Using filter function
odds_filter = list(filter(lambda x: x % 2 != 0, numbers))
evens_filter = list(filter(lambda x: x % 2 == 0, numbers))

print("\nApproach 3 - Filter:")
print("Odds:", odds_filter)
print("Evens:", evens_filter)

# Approach 4: Using partition (functional approach)
def partition(pred, iterable):
    trues = []
    falses = []
    for item in iterable:
        if pred(item):
            trues.append(item)
        else:
            falses.append(item)
    return trues, falses

odds_part, evens_part = partition(lambda x: x % 2 != 0, numbers)
print("\nApproach 4 - Partition function:")
print("Odds:", odds_part)
print("Evens:", evens_part)