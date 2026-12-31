class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        nums = [str(i) for i in range(1, n + 1)]
        result = ""

        k -= 1

        fact = 1
        for i in range(1, n):
            fact *= i

        while nums:
            index = k // fact
            result += nums.pop(index)

            if not nums:
                break

            k %= fact
            fact //= len(nums)

        return result