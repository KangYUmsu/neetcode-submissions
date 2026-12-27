class Solution:
    def trap(self, height: List[int]) -> int:
        leftmax_list = []
        rightmax_list = []
        leftmax = height[0]
        rightmax = height[-1]
        for i in range(len(height)):
            leftmax = max(leftmax, height[i])
            rightmax = max(rightmax, height[len(height) - 1 - i])
            leftmax_list.append(leftmax)
            rightmax_list.append(rightmax)
        water = 0
        for j in range(len(height)):
            water += min(leftmax_list[j], rightmax_list[len(height) - 1 - j]) - height[j]
        return water

        
            