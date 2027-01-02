class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
       
        length = len(nums[0])
        empty = ""
        for i in range(0, length + 5, 1):
            binary = format(i, f"0{length}b")
            if binary not in nums:
                return binary
        return empty
