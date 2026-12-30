class Solution:
    def twoSum(self, arr: list[int], target: int) -> bool:

        seen = set()
        
        for num in arr:
            val = target - num 
            if val not in seen:
                seen.add(num)
            else:
                return True
                
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna