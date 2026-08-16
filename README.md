# Python Basics - Mini Project

This repository contains solutions to a three-part Python mini-project covering foundational programming concepts[cite: 1]. It serves as a practical demonstration of working with core Python data structures, control flows, and function mechanics[cite: 1].

## Repository Contents

### 1. Student Result Analyzer (`q1_result_analyzer.py`)
A script that analyzes a student's performance across 5 subjects[cite: 1]. 
* **What it does:** Calculates total marks, average, assigns a letter grade (A, B, C, D, or Fail), and identifies any specific subjects where the score was below 40[cite: 1].
* **Concepts highlighted:** `int` / `float` / `str` variables, `if-elif-else` conditionals, `for` loops, lists, and basic function creation[cite: 1].

### 2. Library Book Management System (`q2_library_system.py`)
A small system to manage library books, borrowing history, and members using appropriate data structures[cite: 1].
* **What it does:** Allows adding books to a catalog, registering unique members, borrowing books, returning books, and displaying currently available books[cite: 1].
* **Concepts highlighted:** 
  * **Dictionary:** For fast lookups of the library catalog by book ID[cite: 1].
  * **Tuple:** For storing immutable book details (title, author, year)[cite: 1].
  * **List:** For maintaining the borrowing history order[cite: 1].
  * **Set:** For storing unique member IDs and preventing duplicates[cite: 1].

### 3. Shopping Cart with Default & Mutable Pitfall (`q3_shopping_cart.py`)
An implementation of a shopping cart that specifically addresses a common Python "gotcha"[cite: 1].
* **What it does:** Demonstrates the hidden bug caused by using mutable default arguments (like `cart=[]`) and fixes it[cite: 1]. It includes a fully functional cart that calculates totals with discounts and proves cart independence for different customers[cite: 1].
* **Concepts highlighted:** Mutable vs. immutable objects, function arguments, pass-by-reference behavior, and handling `TypeError` on tuple modifications[cite: 1]. Includes a discussion section answering conceptual questions[cite: 1].

---

## How to Run the Code

1. Ensure you have Python installed on your machine (Python 3.6 or higher is recommended).
2. Clone this repository to your local machine.
3. Open your terminal or command prompt.
4. Navigate to the directory containing the files.
5. Run the scripts individually using the following commands:
   ```bash
   python q1_result_analyzer.py
   python q2_library_system.py
   python q3_shopping_cart.py
