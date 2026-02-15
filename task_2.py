def common_courses_count() -> int:
    """
    Reads the number of students and their chosen courses, 
    then calculates the number of courses chosen by all students.

    Returns:
        int: The number of courses that are common to every student.
    """
    try:
        line = input("Enter the number of students: ").strip()
        if not line:
            return 0
        
        n = int(line)
        if n <= 0:
            return 0

        first_student_courses = set(input(f"Enter courses for student 1: ").split())
        common_courses = first_student_courses

        for i in range(2, n + 1):
            current_courses = set(input(f"Enter courses for student {i}: ").split())
            common_courses &= current_courses

        return len(common_courses)

    except ValueError:
        print("Invalid input. Please enter a valid natural number.")
        return 0


if __name__ == "__main__":
    result = common_courses_count()
    print(f"Number of courses chosen by all students: {result}")