import sys
sys.path.insert(0, '..')
from src.pascal_mod_p import build_pascal_mod_p_grid

def test_grid_shape():
    grid = build_pascal_mod_p_grid(10, 2)
    assert grid.shape == (10, 10)

def test_row_zero():
    grid = build_pascal_mod_p_grid(5, 2)
    assert grid[0, 0] == 1

def test_known_values():
    grid = build_pascal_mod_p_grid(10, 2)
    assert grid[4, 2] == 0  # C(4,2)=6, 6 mod 2 = 0
    assert grid[4, 0] == 1
    