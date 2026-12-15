class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #backtracking: start at the end and work our way backwards.
        #[1, 2, 3]:
        #start at [], then [3], then to 2, we add a 2 to [2,3] and [3,2] before and after
        #then 1, [1,2,3], [2,1,3], [2,3,1] move in between the existing elements
        n = len(nums)
        # res = []
        seen = set()

        if len(nums) == 0:
            return [[]]

        perms = self.permute(nums[1:]) #O(N)

        for perm in perms:  # O(n) O
            for i in range(n + 1): #O(N)
                perm_copy = perm.copy()

                perm_copy.insert(i, nums[0])
                if tuple(perm_copy) not in seen:
                    #res.append(perm_copy)
                    seen.add(tuple(perm_copy))
        
        return [list(p) for p in seen] #