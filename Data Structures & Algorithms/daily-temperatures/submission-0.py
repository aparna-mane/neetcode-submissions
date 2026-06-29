class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0]* len(temperatures)

        min_stack = []
        for idx, temperature in enumerate(temperatures):
            while min_stack and temperature>min_stack[-1][0]:
                last_temperature, last_index = min_stack.pop()
                results[last_index] = idx - last_index
            min_stack.append((temperature, idx))
        return results