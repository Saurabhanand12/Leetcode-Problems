class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        freq = {}

        for index , num in enumerate(nums):

            comp = target - num
            
            if comp in freq:
                return (index,freq[comp])
            else:
                freq[num] = index

            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna