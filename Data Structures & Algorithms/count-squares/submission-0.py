class CountSquares:

    def __init__(self):
        self.pointCount = defaultdict(int)
        self.pointList = []

    def add(self, point: List[int]) -> None:
        self.pointCount[tuple(point)] += 1
        self.pointList.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.pointList:
            if (abs(x - px) != abs(y - py)) or x == px or y == py:
                continue
            res += (self.pointCount[x, py] * self.pointCount[px, y])
        return res