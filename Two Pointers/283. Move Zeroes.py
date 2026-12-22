class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        read = 0
        write = 0

        while read < len(nums):
            if nums[read] == 0:
                read += 1
                continue
            if nums[write] != nums[read]:
                nums[write] = nums[read]
                nums[read] = 0
            read += 1
            write += 1