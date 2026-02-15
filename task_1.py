def is_number_in_duplicates(sequence_str: str, target_str: str) -> bool:
    """
    Checks whether the target number is among the repeating elements in the sequence.
    Args:
        sequence_str: A string with natural numbers separated by spaces.
        target_str: The line with the number you are looking for.
    Returns:
        True if the number is repeated in the sequence, otherwise False.
    """
    numbers = list(map(int, sequence_str.split()))
    target_number = int(target_str)

    seen = set()
    duplicates = set()

    for num in numbers:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return target_number in duplicates


if __name__ == "__main__":
    input_sequence = input("Enter a sequence of numbers: ")
    input_target = input("Enter the number you are looking for: ")
    result = is_number_in_duplicates(input_sequence, input_target)
    print(result)