#Implement Monkey Banana Problem
# Initialize agent location, box location, and goal flags
monkey = "Door"
box = "Window"
on_box = False
has_banana = False

# Step 1: Monkey moves to the box
print("Monkey walks to the box")
monkey = "box"

# Step 2: Monkey pushes the box beneath the hanging banana
print("Monkey pushes the box below the banana")
box = "Under Banana"
monkey = box

# Step 3: Monkey climbs onto the box and grabs the banana if positioned under it
print("Monkey climbs on the box")
on_box = True
if on_box and box == "Under Banana":
    has_banana = True
print("Monkey grabs the Banana")
print("Has Banana:",has_banana)
