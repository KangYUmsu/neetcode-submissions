class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        height = min(heights[left], heights[right])
        area = height * (right - left)
        while left < right:
            if left > 0 and heights[left] <= height:
                left += 1
                continue
            if right < len(heights) - 1 and heights[right] <= height:
                right -= 1
                continue
            height = min(heights[left], heights[right])
            if height * (right - left) > area:
                area = height * (right - left)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        return area
