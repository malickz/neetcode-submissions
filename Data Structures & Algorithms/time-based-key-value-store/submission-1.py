
class TimeMap:
    def __init__(self):
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map.setdefault(key, []).append([value, timestamp])


    def get(self, key: str, timestamp: int) -> str:
        res = ''
        if key in self.time_map:
            val = self.time_map[key]
            left = 0
            right = len(val) - 1

            while left <= right:
                mid = (left + right) // 2

                if val[mid][1] <= timestamp:
                    res = val[mid][0]
                    left = mid + 1
                else:
                    right = mid - 1
        return res
    


