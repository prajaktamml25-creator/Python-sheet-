car = {
    "brand": "Toyota",
    "model": "Camry",
    "year": 2022,
    "color": "blue"
}

# Remove the color key
car.pop("color")

# Retrieve all key-value pairs
print("Key-value pairs:")

for key, value in car.items():
    print(key, ":", value)

# Check whether a key exists
if "brand" in car:
    print("The 'brand' key exists")
else:
    print("The 'brand' key does not exist")