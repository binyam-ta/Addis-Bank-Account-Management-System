# --- PROBLEM 1: Two Sum ---
# Time Complexity: O(n) - Single pass iteration through the list.
# Space Complexity: O(n) - Storing elements up to 'n' in the hash map.
def two_sum(nums: list, target: int) -> list:

    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    return []


# --- PROBLEM 2: Is Anagram ---
# Time Complexity: O(n) - Two independent linear passes.
# Space Complexity: O(k) - Where k is the number of unique characters (max 26 for English lowercase).
def is_anagram(s: str, t: str) -> bool:

    if len(s) != len(t):
        return False
        
    char_counts = {}
    for char in s:
        char_counts[char] = char_counts.get(char, 0) + 1
        
    for char in t:
        if char not in char_counts or char_counts[char] == 0:
            return False
        char_counts[char] -= 1
        
    return True


# --- PROBLEM 3: First Unique Character ---
# Time Complexity: O(n) - Two loops: one to populate counts, one to find the first 1-count.
# Space Complexity: O(k) - Storage bound by the unique alphabet characters.
def first_uniq_char(s: str) -> int:

    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
        
    for index, char in enumerate(s):
        if counts[char] == 1:
            return index
            
    return -1


# ==================== TEST CASES ====================
print("\n--- Running Hash Map Problem Tests ---")

# Two Sum Tests
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]
print("Two Sum tests passed!")

# Is Anagram Tests
assert is_anagram("anagram", "nagaram") is True
assert is_anagram("rat", "car") is False
assert is_anagram("listen", "silent") is True
print("Is Anagram tests passed!")

# First Unique Character Tests
assert first_uniq_char("leetcode") == 0      # 'l' is unique
assert first_uniq_char("loveleetcode") == 2  # 'v' is unique
assert first_uniq_char("aabb") == -1         # No unique characters
print("First Unique Character tests passed!")