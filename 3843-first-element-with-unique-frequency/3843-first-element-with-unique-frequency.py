class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        fre1 = {}

        for num in freq:
            f = freq[num]

            if f in fre1:
                fre1[f] += 1
            else:
                fre1[f] = 1

        for nu in nums:
            if fre1[freq[nu]] == 1:
                return nu
            

        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna