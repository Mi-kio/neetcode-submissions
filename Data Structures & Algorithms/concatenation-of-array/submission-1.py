# class Solution:
#     def getConcatenation(self, nums: List[int]) -> List[int]:
#         n = len(nums)
#         ans = [0] * (2 * n)
#         ans_len = len(ans)

#         for i in range(0,n):
#             ans[i] = nums[i]
#             ans[i+n] = nums[i]

#         return ans

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []

        for _ in range(2):
            for num in nums:
                ans.append(num)

        return ans

       

        