#Design a Mdel-Based agent that maintains internal stateof room cleanliness
# Maintain internal memory of room cleanliness states
memory = {}
def clean_room(room, is_dirty):
    # Update internal state for the given room
    memory[room] = "Dirty" if is_dirty else "Clean"
    if is_dirty:
        print(f"{room}, is dirty -> Cleaning now")
    else:
        print(f"{room}, is already clean -> Skipping cleaning")
    print("Memory:",memory)
# Test agent actions on two rooms
clean_room("Room A",True)
clean_room("Room B",False)
