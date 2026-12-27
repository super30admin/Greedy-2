from typing import List
from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # Count the frequency of each task
        count = Counter(tasks)

        # Find the maximum task frequency
        max_freq = max(count.values())

        # Count how many tasks have the maximum frequency
        max_count = sum(
            1 for freq in count.values()
            if freq == max_freq
        )

        # Calculate the minimum intervals required
        # based on the most frequent tasks
        intervals = (max_freq - 1) * (n + 1) + max_count

        # If other tasks fill all idle slots,
        # the answer is simply the total number of tasks
        return max(len(tasks), intervals)


# Time Complexity: O(N)
# N is the total number of tasks.
# Counting task frequencies takes O(N).
# Finding max_freq and max_count takes O(26).
# Overall: O(N + 26) = O(N).

# Space Complexity: O(1)
# There are only 26 possible uppercase English letters.
# The frequency dictionary stores at most 26 entries.
# Therefore, O(26) = O(1).