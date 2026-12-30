class Solution:
    def removeDuplicates(self, arr: list[int]) -> list[int]:
        seen = set()
        result = []
        
        for num in arr:
            if num not in seen:
                seen.add(num)
                result.append(num)
                
                
        
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna