from itertools import permutations


def get_permutations() -> None:
    """
    Reads a set of natural numbers and prints all their permutations
    in lexicographical order.
    """
    input_data = input("Enter natural numbers separated by space: ").strip()
    if not input_data:
        return

    numbers = sorted(input_data.split(), key=int)
    
    all_permutations = permutations(numbers)

    for p in all_permutations:
        print(" ".join(p))


if __name__ == "__main__":
    get_permutations()