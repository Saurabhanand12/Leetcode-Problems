class Solution:
    def removeDuplicates(self, arr: list[int]) -> list[int]:
        val = set()
        # code here
        for num in arr:
            val.add(num)
            
        
        ans = []
        
        for num in val:
            ans.append(num)
            
        
        ans.sort()
            
    
        return ans;

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna