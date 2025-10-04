from dataclasses import dataclass
from typing import Iterable, List


@dataclass
class EvenSquareProcessor:
    """Processor that computes squares of even integers from an input iterable."""
    numbers: Iterable[int]

    def compute_even_squares(self) -> List[int]:
        """
        Compute and return the squares of even integers from the stored iterable.

        Returns:
            A list of integers corresponding to n*n for each even n in self.numbers,
            preserving the original order.
        """
        return [n * n for n in self.numbers if n % 2 == 0]


def proc(dados: Iterable[int]) -> List[int]:
    """
    Return a list of squares for even integers from the input iterable.

    Args:
        dados: An iterable of integers.

    Returns:
        A list containing squares of each even integer from dados, in the same order.
    """
    processor = EvenSquareProcessor(dados)
    return processor.compute_even_squares()