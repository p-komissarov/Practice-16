def count_unique_preferences() -> int:
    """
    Calculates how many products are liked ONLY by SweetTooth.
    Reads SweetTooth's preferences, the number of friends, and their preferences.
    
    Returns:
        int: The number of items unique to SweetTooth.
    """
    sweet_tooth_input = input("Enter SweetTooth's preferences: ").strip()
    if not sweet_tooth_input:
        return 0
    
    sweet_tooth_set = set(sweet_tooth_input.split())

    try:
        friends_count_input = input("Enter the number of friends: ").strip()
        n = int(friends_count_input)
    except ValueError:
        return 0

    all_friends_preferences = set()
    for i in range(n):
        friend_prefs = input(f"Enter preferences for friend {i + 1}: ").split()
        all_friends_preferences.update(friend_prefs)

    unique_to_sweet_tooth = sweet_tooth_set - all_friends_preferences

    return len(unique_to_sweet_tooth)


if __name__ == "__main__":
    result = count_unique_preferences()
    print(f"Number of products liked only by SweetTooth: {result}")