class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        sortedNums = sorted(nums)
        res = []

        subset = []
        def dfs(i, total):
            if total == target:
                res.append(subset.copy())
                return

            if i >= len(nums) or total + sortedNums[i] > target:
                return

            subset.append(sortedNums[i])
            dfs(i, total + sortedNums[i])
            subset.pop()

            dfs(i + 1, total)

        dfs(0, 0)
        return res

        
        

            



        