from itertools import combinations


def get_k_element_subsets() -> None:
    """
    Reads a set of natural numbers and a number K, then prints all 
    subsets of size K.
    """
    input_data = input("Enter natural numbers: ").strip()
    k_input = input("Enter K: ").strip()

    if not input_data or not k_input:
        return

    elements = input_data.split()
    k = int(k_input)

    k_subsets = list(combinations(elements, k))

    for subset in k_subsets:
        print(list(subset))


if __name__ == "__main__":
    get_k_element_subsets()