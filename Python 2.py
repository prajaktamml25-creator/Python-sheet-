numbers = [100, 50, 400, 500]

# Change the second element to 200
numbers[1] = 200
print("After changing second element:", numbers)

# Append 600
numbers.append(600)
print("After appending 600:", numbers)

# Insert 300 at index 2
numbers.insert(2, 300)
print("After inserting 300:", numbers)

# Remove 600 by value
numbers.remove(600)
print("After removing 600:", numbers)

# Remove element at index 0
numbers.pop(0)
print("After removing index 0:", numbers)