# Test Cases

## Test Case 1

Input:
Booked Courts = [5v5-A]

Expected Output:

Blocked Courts:
[7v7-A]

Available Courts:
[5v5-B, 5v5-C, 7v7-B]

---

## Test Case 2

Input:
Booked Courts = [7v7-A]

Expected Output:

Blocked Courts:
[5v5-A, 5v5-B]

Available Courts:
[5v5-C, 7v7-B]

---

## Test Case 3

Input:
Booked Courts = [5v5-A, 5v5-B]

Expected Output:

Blocked Courts:
[7v7-A, 7v7-B]

Available Courts:
[5v5-C]

---

## Test Case 4

Input:
Booked Courts = [7v7-A, 7v7-B]

Expected Output:

Blocked Courts:
[5v5-A, 5v5-B, 5v5-C]

Available Courts:
[]

---

## Edge Case 1

Input:
Booked Courts = []

Expected Output:

Blocked Courts:
[]

Available Courts:
[5v5-A, 5v5-B, 5v5-C, 7v7-A, 7v7-B]

---

## Edge Case 2

Input:
Booked Courts = [5v5-A, 7v7-B]

Expected Output:

Blocked Courts:
[7v7-A, 5v5-B, 5v5-C]

Available Courts:
[]
mkdir screenshots