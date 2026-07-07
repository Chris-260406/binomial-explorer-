import numpy as np
import matplotlib.pyplot as plt
from .lucas import lucas_theorem_mod_p

def build_pascal_mod_p_grid(size: int, p: int) -> np.ndarray:
    grid = np.zeros((size, size), dtype=int)
    for n in range(size):
        for k in range(n + 1):
            grid[n, k] = lucas_theorem_mod_p(n, k, p)
    return grid

def plot_pascal_mod_p(size: int = 128, p: int = 2, save_path: str = None):
    grid = build_pascal_mod_p_grid(size, p)
    mask = grid == 0
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(mask, cmap='binary_r')
    ax.set_title(f"Pascal's Triangle mod {p} (size={size})")
    ax.axis('off')
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    plot_pascal_mod_p(size=128, p=2, save_path="pascal_mod_2.png")
    