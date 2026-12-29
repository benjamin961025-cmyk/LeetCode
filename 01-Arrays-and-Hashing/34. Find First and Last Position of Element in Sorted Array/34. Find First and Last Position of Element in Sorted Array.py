class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:


        def binarysearch(nums, target, leftbias):

            l, r = 0, len(nums)-1
            i = -1
            while l<=r:
                m = r-l//2

                if nums[m]<target:
                    l=m+1
                elif nums[m]>target:
                    r=m-1
                else:
                    i = m
                    if leftbias:
                        r = m-1
                    else:
                        l = m+1
            return i
        left = binarysearch(nums,target,True)
        right = binarysearch(nums,target,False)
        return [left,right]