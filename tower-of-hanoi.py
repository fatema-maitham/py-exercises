def hanoi_solver(n):
    # Initialize rods: A (source), B (auxiliary), C (destination)
    A = list(range(n, 0, -1))
    B = []
    C = []

    # List to store all steps as strings
    steps = []

    # Helper function to record the current state
    def record():
        steps.append(f"{A} {B} {C}")

    # Recursive Hanoi function
    def move_disks(num, source, target, auxiliary):
        if num == 1:
            # Move top disk from source to target
            target.append(source.pop())
            record()
        else:
            # Move n-1 disks from source to auxiliary
            move_disks(num - 1, source, auxiliary, target)
            # Move remaining disk to target
            target.append(source.pop())
            record()
            # Move n-1 disks from auxiliary to target
            move_disks(num - 1, auxiliary, target, source)

    # Record initial state
    record()
    # Solve the puzzle
    move_disks(n, A, C, B)

    # Return all steps as a single string with newlines
    return "\n".join(steps)


# Example usage:
if __name__ == "__main__":
    print(hanoi_solver(3))
