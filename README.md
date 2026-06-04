# Sportomic Arena Booking Availability Engine

## Overview
The solution uses an overlap-based relationship mapping instead of hardcoded conditions. This design makes the system scalable, maintainable, and capable of handling future court configurations with minimal code changes

This project is developed as part of the Sportomic Software Developer Technical Assignment.

The objective is to build an availability engine that manages bookings for a turf that can be configured as:

* 2 x 7v7 Courts
  OR
* 3 x 5v5 Courts

Since all courts share the same physical space, booking one court affects the availability of overlapping courts.

The system dynamically determines:

* Booked Courts
* Blocked Courts
* Available Courts

for any booking combination.

---

## Problem Statement

A single turf can be divided into:

### Large Courts

* 7v7-A
* 7v7-B

### Small Courts

* 5v5-A
* 5v5-B
* 5v5-C

Because these courts overlap physically:

* Booking a 5v5 court may block one or more 7v7 courts.
* Booking a 7v7 court may block one or more 5v5 courts.

The goal is to correctly calculate availability based on existing bookings.

---

## Technology Stack

### Backend

* Python
* Django

### Frontend

* HTML
* CSS
* Bootstrap

### Tools

* Git
* GitHub
* VS Code

---

## Project Structure

sportomic_booking/

├── manage.py

├── sportomic_booking/

│ ├── settings.py

│ └── urls.py

├── booking/

│ ├── views.py

│ ├── urls.py

│ ├── logic.py

│ ├── forms.py

│ └── templates/

│ └── booking/

│ └── index.html

---

## Approach

The solution uses an overlap mapping strategy.

Each court maintains a relationship with courts occupying the same physical space.

Example:

5v5-A → blocks 7v7-A

7v7-A → blocks 5v5-A and 5v5-B

When a booking is received:

1. Identify overlapping courts.
2. Mark overlapping courts as blocked.
3. Combine booked and blocked courts.
4. Calculate remaining available courts.

This approach avoids hardcoding scenarios and supports future scalability.

---

## Features

* Dynamic availability calculation
* Multiple booking support
* Court overlap handling
* User-friendly web interface
* Scalable business logic
* Edge case support

---

## Test Cases

### Test Case 1

Input:

Booked:
5v5-A

Output:

Blocked:
7v7-A

Available:
5v5-B, 5v5-C, 7v7-B

---

### Test Case 2

Input:

Booked:
7v7-A

Output:

Blocked:
5v5-A, 5v5-B

Available:
5v5-C, 7v7-B

---

### Test Case 3

Input:

Booked:
5v5-A, 5v5-B

Output:

Blocked:
7v7-A, 7v7-B

Available:
5v5-C

---

### Test Case 4

Input:

Booked:
7v7-A, 7v7-B

Output:

Blocked:
5v5-A, 5v5-B, 5v5-C

Available:
None

---

## Edge Cases Considered

* No courts booked
* All courts occupied
* Multiple overlapping bookings
* Duplicate selections
* Invalid booking combinations

---

## Installation

### Clone Project

git clone <repository_url>

### Create Virtual Environment

python -m venv env

### Activate Environment

Windows:

env\Scripts\activate

### Install Dependencies

pip install django

### Run Server

python manage.py runserver

### Open Browser

http://127.0.0.1:8000/

---

## Future Improvements

* Database integration
* Booking time slots
* Admin panel
* REST API support
* Real-time availability updates
* User authentication

---

## Author

Mangesh Pawar

