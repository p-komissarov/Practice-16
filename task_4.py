def is_number_in_intersection() -> bool:
    """
    Checks if a given number exists in the intersection of two sets.
    Reads two lines of numbers representing sets and a third line with a target number.
    
    Returns:
        bool: True if the target number is present in both sets, False otherwise.
    """
    first_set_input = input("Enter elements of the first set: ").strip()
    second_set_input = input("Enter elements of the second set: ").strip()
    target_input = input("Enter the target number: ").strip()

    if not first_set_input or not second_set_input or not target_input:
        return False

    set_a = set(first_set_input.split())
    set_b = set(second_set_input.split())
    
    intersection = set_a & set_b

    return target_input in intersection


if __name__ == "__main__":
    result = is_number_in_intersection()
    print(result)