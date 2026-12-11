#Solve Tower of Hanoi using recursion
# Move n disks from source to destination using auxiliary peg recursively
def tower_of_hanoi(n,source,auxiliary,destination):
    # Base case: move single disk directly
    if n == 1:
        print(f"Move Disk 1 from {source} to {destination}")
        return
    # Move top n-1 disks to auxiliary, move largest disk, then move n-1 disks to destination
    tower_of_hanoi(n - 1,source,destination,auxiliary)
    print(f"Move Disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1,auxiliary,source,destination)

# Read number of disks and solve for pegs A, B, and C
n = int(input("Enter the number of disks:"))
tower_of_hanoi(n,"A","B","C")
