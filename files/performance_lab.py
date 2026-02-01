"""
Performance Lab – Algorithm Implementation and Analysis
"""

# --------------------------------------------------
# Problem 1
# Scenario: Find the maximum value in a list of numbers.
# --------------------------------------------------

def find_max(numbers):
    if not numbers:
        return None

    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value


# Test cases
print(find_max([1, 5, 3, 9, 2]))   # Expected: 9
print(find_max([-3, -1, -7]))     # Expected: -1
print(find_max([]))               # Expected: None

"""
Performance Analysis:
Best-case time complexity: O(n), because the function must still scan the list.
Worst-case time complexity: O(n), since every element is checked.
Average-case time complexity: O(n).
Space complexity: O(1), because only a single variable is used.
This approach was chosen for simplicity and clarity.
It cannot be optimized further without changing the problem constraints.
"""

# --------------------------------------------------
# Problem 2
# Scenario: Determine if a value exists in a list.
# --------------------------------------------------

def contains_value(items, target):
    for item in items:
        if item == target:
            return True
    return False


# Test cases
print(contains_value([1, 2, 3, 4], 3))   # Expected: True
print(contains_value([1, 2, 3, 4], 5))   # Expected: False
print(contains_value([], 1))             # Expected: False

"""
Performance Analysis:
Best-case time complexity: O(1) if the target is the first element.
Worst-case time complexity: O(n) if the target is last or not present.
Average-case time complexity: O(n).
Space complexity: O(1), since no additional data structures are used.
This linear search is simple but could be optimized using a set.
The trade-off would be higher memory usage.
"""

# --------------------------------------------------
# Problem 3
# Scenario: Count the frequency of each number in a list.
# --------------------------------------------------

def frequency_count(numbers):
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1
    return counts


# Test cases
print(frequency_count([1, 2, 2, 3, 3, 3]))
print(frequency_count([]))

"""
Performance Analysis:
Best-case time complexity: O(n).
Worst-case time complexity: O(n).
Average-case time complexity: O(n).
Space complexity: O(n), because a dictionary stores unique elements.
This approach was chosen for fast lookup and updates.
Optimization is limited since counting requires reading all elements.
"""

# --------------------------------------------------
# Problem 4
# Scenario: Reverse a string.
# --------------------------------------------------

def reverse_string(text):
    return text[::-1]


# Test cases
print(reverse_string("hello"))   # Expected: "olleh"
print(reverse_string(""))        # Expected: ""

"""
Performance Analysis:
Best-case time complexity: O(n).
Worst-case time complexity: O(n).
Average-case time complexity: O(n).
Space complexity: O(n), because a new string is created.
This solution is concise and readable.
Optimization would reduce readability with little performance gain.
"""

# --------------------------------------------------
# Problem 5
# Scenario: Find the first duplicate value in a list.
# --------------------------------------------------

def first_duplicate(numbers):
    seen = set()
    for num in numbers:
        if num in seen:
            return num
        seen.add(num)
    return None


# Test cases
print(first_duplicate([1, 2, 3, 2]))   # Expected: 2
print(first_duplicate([1, 2, 3]))      # Expected: None
print(first_duplicate([]))             # Expected: None

"""
Performance Analysis:
Best-case time complexity: O(1) if a duplicate appears early.
Worst-case time complexity: O(n).
Average-case time complexity: O(n).
Space complexity: O(n), due to the set storing visited values.
This approach improves performance compared to a nested loop.
The trade-off is increased memory usage.
"""

# --------------------------------------------------
# Optimization Section
# --------------------------------------------------
# Optimized version of Problem 2 using a set.

def contains_value_optimized(items, target):
    return target in set(items)


"""
Optimization Explanation:
The original solution used a linear search with O(n) time complexity.
This optimized version converts the list to a set, allowing O(1) average lookup time.
The trade-off is increased space complexity from O(1) to O(n).
This optimization is useful when many lookups are required.
"""
