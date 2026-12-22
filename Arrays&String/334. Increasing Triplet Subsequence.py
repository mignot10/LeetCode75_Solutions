class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float ('inf')
        second = float('inf')

        for current in nums:
            if current <= first:
                first = current
            elif current <= second:
                second = current
            else:
                return True
        
        return False