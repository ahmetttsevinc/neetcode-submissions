class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        left, right = 0, len(people)-1
        count = 0
        while left <= right:
            if people[left] + people[right]<=limit: #take two people if its possible
                count += 1
                left += 1
                right -= 1
            elif people[right] <= limit: # or take a big from right
                count += 1
                right -= 1
        return count
