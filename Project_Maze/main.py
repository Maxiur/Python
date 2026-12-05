from pathlib import Path
from random import shuffle


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, x: int):
        if x == self.parent[x]:
            return x

        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            if self.rank[root_x] >= self.rank[root_y]:
                self.rank[root_x] += self.rank[root_y]
                self.parent[root_y] = root_x
            else:
                self.rank[root_y] += self.rank[root_x]
                self.parent[root_x] = root_y

            return True

        return False


def kruskal_maze(n: int, m: int):
    walls = []

    for row in range(n):
        for col in range(m):
            cell = row * m + col
            if col + 1 < m:
                # sąsiad z prawej strony
                walls.append((cell, cell + 1))
            if row + 1 < n:
                # sąsiad z dołu
                walls.append((cell, cell + m))

    shuffle(walls)

    uf = UnionFind(n * m)
    passages = set()

    for x, y in walls:
        # jesli nie maja tych samych rodziców, uda się je połączyć
        if uf.union(x, y):
            passages.add((x, y))

            if len(passages) == n * m - 1:
                break

    return passages


def save_svg(n, m, passages, filename="labirynt.svg"):
    size = 24
    width, height = m * size, n * size

    # Obrys z dwiema przerwami.
    walls = [
        f"M {size} 0 H {width} V {height}",
        f"M {width - size} {height} H 0 V 0",
    ]

    for row in range(n):
        for col in range(m):
            cell = row * m + col
            x, y = col * size, row * size

            if col + 1 < m and (cell, cell + 1) not in passages:
                walls.append(f"M {x + size} {y} v {size}")

            if row + 1 < n and (cell, cell + m) not in passages:
                walls.append(f"M {x} {y + size} h {size}")

    path = " ".join(walls)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="-2 -2 {width + 4} {height + 4}">
  <rect x="-2" y="-2" width="{width + 4}" height="{height + 4}" fill="white"/>
  <path d="{path}" fill="none" stroke="black" stroke-width="2"/>
</svg>"""
    Path(filename).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    n, m = 120, 200
    save_svg(n, m, kruskal_maze(n, m))
    print("Zapisano labirynt.svg.")
