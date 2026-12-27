from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        # Store the last occurrence of every character
        last_index = {}

        for i, char in enumerate(s):
            last_index[char] = i

        res = []
        start = 0
        end = 0

        for i, char in enumerate(s):

            # Extend the partition to include the
            # last occurrence of the current character
            end = max(end, last_index[char])

            # All characters in the current partition
            # are contained within this boundary
            if i == end:

                # Calculate the partition length
                res.append(end - start + 1)

                # Start the next partition
                start = i + 1

        return res


# Time Complexity: O(n)
# First traversal stores the last occurrence: O(n).
# Second traversal identifies partitions: O(n).
# Hash map lookups take O(1) on average.
# Overall: O(n) + O(n) = O(n).

# Space Complexity: O(1)
# The input contains only lowercase English letters.
# The hash map stores at most 26 characters.
# Therefore, O(26) = O(1) auxiliary space.
# The output list also contains at most 26 partitions.