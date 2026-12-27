from typing import List

class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:

        # Sort by height in descending order.
        # If heights are equal, sort by k in ascending order.
        people.sort(key=lambda p: (-p[0], p[1]))

        res = []

        for person in people:

            # person[0] = height
            # person[1] = number of people in front
            # whose height is greater than or equal to
            # the current person's height

            # Insert the person at index k
            res.insert(person[1], person)

        return res


# Time Complexity: O(n^2)
# Sorting the people array takes O(n log n).
# Inserting into a Python list takes O(n) in the worst case
# because existing elements may need to be shifted.
# We perform n insertions, resulting in O(n^2).
# Overall: O(n log n + n^2) = O(n^2).

# Space Complexity: O(n)
# The result array stores n people.
# Python's sorting algorithm can also use O(n) auxiliary space.