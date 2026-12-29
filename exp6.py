## Experiment 6: Vacuum Cleaner
rooms = {"A": "Dirty", "B": "Dirty"}
location = "A"
cost = 0

print("Initial state:", rooms)
for _ in range(2):
    if rooms[location] == "Dirty":
        print(f"Vacuum at {location}: Dirty -> Suck")
        rooms[location] = "Clean"
        cost += 1
    else:
        print(f"Vacuum at {location}: already Clean")
    if "Dirty" in rooms.values():
        location = "B" if location == "A" else "A"
        print("Move to", location)
        cost += 1

print("Final state:", rooms)
print("Total cost:", cost)
