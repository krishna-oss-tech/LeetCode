class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i=0
        for j in range(len(nums)):
            if nums[i]!=0:
                i=i+1
            elif nums[j]==0:
                j=j+1
            else:
                temp=nums[i]
                nums[i]=nums[j]
                nums[j]=temp
                i=i+1
                j=j+1
        
