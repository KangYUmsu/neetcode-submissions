class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        leftmax_list = [0] * n
        rightmax_list = [0] * n
        leftmax = height[0]
        rightmax = height[-1]
        for i in range(n):
            leftmax = max(leftmax, height[i])
            rightmax = max(rightmax, height[len(height) - 1 - i])
            leftmax_list[i] = leftmax
            rightmax_list[n-1-i] = rightmax
        water = 0
        for j in range(n):
            water += min(leftmax_list[j], rightmax_list[j]) - height[j]
        return water