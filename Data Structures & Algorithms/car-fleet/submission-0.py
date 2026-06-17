class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        det = sorted(list(zip(position,speed)),reverse=True)
        stack = []
        for i in range(len(det)):
            time = (target - det[i][0]) / det[i][1]
            if not stack:
                stack.append(time)
            elif time > stack[-1]:
                stack.append(time)
            else:
                pass
        return len(stack)