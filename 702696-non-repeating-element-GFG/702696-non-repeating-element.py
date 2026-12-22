class Solution:
    def firstNonRepeating(self, arr):
        freq = {}
        
        for num in arr:
            if num in freq:
                freq[num] += 1
                
            else:
                freq[num] = 1
    
        for nu in freq:
            if freq[nu] == 1:
                return nu
                
        return 0;

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna