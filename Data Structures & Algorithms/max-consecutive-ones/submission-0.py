class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        one=0
        max_one=0
        for i in nums:
            if i==1:
                one+=1
            else:
                one=0
            if one > max_one: max_one = one
        return max_one