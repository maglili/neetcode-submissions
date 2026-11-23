class CountSquares:
    def __init__(self):
        self.pts = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.pts[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.pts.keys():
            dx, dy = abs(px - x), abs(py - y)
            if dx == dy and dx != 0:
                res += self.pts[(x, y)] * self.pts.get((px, y), 0) * self.pts.get((x, py), 0)
        return res
