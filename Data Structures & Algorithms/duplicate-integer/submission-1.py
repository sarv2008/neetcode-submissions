class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if nums ==[]:
            return False
        l=[nums[0]]
        for i in range(1,len(nums)):
            if nums[i] in l:
                return True
            else:
                l.append(nums[i])
        return False
        