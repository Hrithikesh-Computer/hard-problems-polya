from functools import cmp_to_key
from math import gcd

Point = tuple[int, int]


def generate_points(count: int) -> list[Point]:
    if isinstance(count, bool) or not isinstance(count, int) or count < 0:
        raise ValueError("count must be a non-negative integer")
    points: list[Point] = []
    state = 290797
    for _ in range(count):
        state = state * state % 50515093
        x = state % 2000 - 1000
        state = state * state % 50515093
        y = state % 2000 - 1000
        points.append((x, y))
    return points


def cross(a: Point, b: Point, c: Point) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _polar_compare(anchor: Point, points: list[Point], i: int, j: int) -> int:
    ax, ay = anchor
    ix, iy = points[i][0] - ax, points[i][1] - ay
    jx, jy = points[j][0] - ax, points[j][1] - ay
    half_i = 0 if iy > 0 or (iy == 0 and ix >= 0) else 1
    half_j = 0 if jy > 0 or (jy == 0 and jx >= 0) else 1
    if half_i != half_j:
        return -1 if half_i < half_j else 1
    turn = ix * jy - iy * jx
    if turn:
        return -1 if turn > 0 else 1
    distance_i = ix * ix + iy * iy
    distance_j = jx * jx + jy * jy
    return (distance_i > distance_j) - (distance_i < distance_j)


def _left_of_edge_masks(points: list[Point]) -> list[list[int]]:
    """Bitmasks of points strictly left of each directed point pair."""
    count = len(points)
    masks = [[0] * count for _ in range(count)]
    for anchor_index, anchor in enumerate(points):
        order = [i for i in range(count) if i != anchor_index]

        def compare_indices(i: int, j: int) -> int:
            return _polar_compare(anchor, points, i, j)

        order.sort(key=cmp_to_key(compare_indices))
        if not order:
            continue
        doubled = order + order
        end = 1
        window = 0
        for position, target in enumerate(order):
            if end < position + 1:
                end = position + 1
                window = 0
            vx = points[target][0] - anchor[0]
            vy = points[target][1] - anchor[1]
            while end < position + len(order):
                candidate = doubled[end]
                wx = points[candidate][0] - anchor[0]
                wy = points[candidate][1] - anchor[1]
                turn = vx * wy - vy * wx
                if turn > 0:
                    window |= 1 << candidate
                    end += 1
                elif turn == 0 and vx * wx + vy * wy > 0:
                    end += 1
                else:
                    break
            masks[anchor_index][target] = window
            window &= ~(1 << doubled[position + 1])
    return masks


def _clear_anchor_segments(points: list[Point]) -> list[list[bool]]:
    """Whether an open segment from each anchor contains another point."""
    count = len(points)
    clear = [[True] * count for _ in range(count)]
    for anchor_index, (ax, ay) in enumerate(points):
        clear[anchor_index][anchor_index] = False
        rays: dict[Point, list[tuple[int, int]]] = {}
        for target, (x, y) in enumerate(points):
            if target == anchor_index:
                continue
            dx, dy = x - ax, y - ay
            divisor = gcd(abs(dx), abs(dy))
            direction = (dx // divisor, dy // divisor)
            rays.setdefault(direction, []).append((dx * dx + dy * dy, target))
        for ray in rays.values():
            ray.sort()
            for _, target in ray[1:]:
                clear[anchor_index][target] = False
    return clear


def largest_empty_convex_hole_twice(points: list[Point]) -> int:
    """Return twice the largest empty convex-hole area using exact predicates."""
    points = sorted(set(points))
    if len(points) < 3:
        return 0
    if any(
        len(point) != 2 or any(isinstance(value, bool) or not isinstance(value, int) for value in point)
        for point in points
    ):
        raise ValueError("points must contain integer coordinate pairs")

    left = _left_of_edge_masks(points)
    clear = _clear_anchor_segments(points)
    best = 0

    for anchor_index, anchor in enumerate(points):
        candidates = [
            i
            for i, (x, y) in enumerate(points)
            if i != anchor_index and (y > anchor[1] or (y == anchor[1] and x > anchor[0]))
        ]

        def compare_candidates(i: int, j: int) -> int:
            return _polar_compare(anchor, points, i, j)

        candidates.sort(key=cmp_to_key(compare_candidates))
        size = len(candidates)
        if size < 2:
            continue

        successors: list[list[tuple[int, int]]] = [[] for _ in range(size)]
        for first_pos in range(size - 1):
            first = candidates[first_pos]
            for second_pos in range(first_pos + 1, size):
                second = candidates[second_pos]
                area = cross(anchor, points[first], points[second])
                if area <= 0:
                    continue
                interior = left[anchor_index][first] & left[first][second] & left[second][anchor_index]
                if interior == 0:
                    successors[first_pos].append((second_pos, area))

        chains: list[dict[int, int]] = [dict() for _ in range(size)]
        for first_pos in range(size - 1):
            for second_pos, area in successors[first_pos]:
                chains[second_pos][first_pos] = area

        for current_pos, current in enumerate(candidates):
            for previous_pos, area in chains[current_pos].items():
                previous = candidates[previous_pos]
                if cross(points[previous], points[current], anchor) > 0:
                    best = max(best, area)

            if not clear[anchor_index][current]:
                continue
            for previous_pos, area in tuple(chains[current_pos].items()):
                previous = candidates[previous_pos]
                for next_pos, triangle_area in successors[current_pos]:
                    next_point = candidates[next_pos]
                    if cross(points[previous], points[current], points[next_point]) <= 0:
                        continue
                    new_area = area + triangle_area
                    chains[next_pos][current_pos] = max(chains[next_pos].get(current_pos, 0), new_area)

    return best


def largest_empty_convex_hole(points: list[Point]) -> float:
    return largest_empty_convex_hole_twice(points) / 2.0
