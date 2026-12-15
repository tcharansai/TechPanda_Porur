# Given two rectangles, find if the given two rectangles overlap or not.
l1 = [0, 10]  # Bottom-left corner of rectangle 1
r1 = [10, 0]  # Top-right corner of rectangle 1
l2 = [5, 5]   # Bottom-left corner of rectangle 2
r2 = [15, 0]  # Top-right corner of rectangle 2
if (l1 >= r2 or l2 >= r1):
    print("No Overlap")
elif (r1 <= r2 or r2 <= r1):
    print("No Overlap")
else:
    print("Overlap")