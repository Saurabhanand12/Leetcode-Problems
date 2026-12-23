class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        # code here
        seen = set()
        ans = []
        
        for num in arr:
            if num in seen:
                ans.append(num)
            else:
                seen.add(num)
        
                
        return ans
                

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna