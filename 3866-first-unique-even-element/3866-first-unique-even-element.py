class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else: 
                freq[num] = 1

        for nu in freq:
            if freq[nu] == 1:
                if nu % 2 == 0:
                    return nu

        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna