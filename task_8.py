from itertools import combinations


def get_all_subsets() -> None:
    """
    Reads a set of natural numbers and prints all possible subsets,
    including the empty set and the set itself.
    """
    input_data = input("Enter natural numbers separated by space: ").strip()
    if not input_data:
        print([])
        return

    elements = input_data.split()
    subsets = []

    for r in range(len(elements) + 1):
        for combo in combinations(elements, r):
            subsets.append(list(combo))

    for subset in subsets:
        print(subset)


if __name__ == "__main__":
    get_all_subsets()