class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        # code here
        freq = {}
        ans = []
        
        for num in arr:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
                
        
        for num in freq:
            if freq[num] > 1 :
                ans.append(num)
                
        return ans
                

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna