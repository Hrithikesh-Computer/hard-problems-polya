import random

from test_support import load_module

solution = load_module(
    "convex_holes_solution",
    "project-euler/0252-convex-holes/solution.py",
)
brute = load_module(
    "convex_holes_brute",
    "project-euler/0252-convex-holes/brute.py",
)


def test_point_generator_matches_published_prefix() -> None:
    assert solution.generate_points(3) == [
        (527, 144),
        (-488, 732),
        (-454, -947),
    ]


def test_hole_area_with_boundary_points_and_simple_shapes() -> None:
    square_with_center_and_edge_point = [
        (0, 0),
        (4, 0),
        (4, 4),
        (0, 4),
        (2, 2),
        (2, 0),
    ]
    assert solution.largest_empty_convex_hole_twice(square_with_center_and_edge_point) == 16
    assert solution.largest_empty_convex_hole([(0, 0), (2, 0), (0, 2)]) == 2.0
    assert solution.largest_empty_convex_hole([(0, 0), (1, 0), (2, 0)]) == 0.0


def test_empty_hole_solver_matches_exhaustive_oracle() -> None:
    rng = random.Random(252)
    for count in range(3, 10):
        for _ in range(12):
            points = list({(rng.randint(-8, 8), rng.randint(-8, 8)) for _ in range(count)})
            assert solution.largest_empty_convex_hole_twice(points) == brute.largest_empty_convex_hole_twice(points)


def test_twenty_point_published_example() -> None:
    assert solution.largest_empty_convex_hole(solution.generate_points(20)) == 1049694.5


def test_full_problem_answer() -> None:
    assert solution.largest_empty_convex_hole(solution.generate_points(500)) == 104924.0
