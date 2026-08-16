# ==========================================
# Part A — Spot the Bug
# ==========================================
"""
The provided function:
def add_item(item, cart=[]):
    cart.append(item)
    return cart

Hidden Bug Explanation:
In Python, default arguments are evaluated ONLY ONCE at the time the function is defined, 
not each time the function is called. Because a list `[]` is a mutable object, every time 
you call `add_item` without explicitly passing a `cart`, it appends the item to the EXACT 
SAME list object in memory.

Predicted Output:
['apple']
['apple', 'banana']          # Bug! It remembers 'apple' from the first call.
['bread', 'milk']            # Works fine because we passed a new list explicitly.
['apple', 'banana', 'eggs']  # Bug! Re-uses the modified default list from earlier.
"""

# ==========================================
# Part B — Fix It
# ==========================================
# The correct way to handle mutable default arguments is to use `None`.
def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []  # Creates a fresh, new list every time it's needed
    cart.append(item)
    return cart

# ==========================================
# Part C — Build the Cart
# ==========================================

# 1. Function create_cart
def create_cart(owner, discount=0):
    # discount=0 is safe because integers are immutable default arguments.
    return {"owner": owner, "items": [], "discount": discount}

# 2. Function add_to_cart
def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({"name": name, "price": price, "qty": qty})

# 3. Function update_price
def update_price(price_tuple, new_price):
    print("\nAttempting to modify a tuple...")
    try:
        price_tuple[0] = new_price
    except TypeError as e:
        print(f"TypeError raised: {e}")
        # Explanation: Tuples are immutable, meaning once they are created in memory, 
        # you cannot alter, add, or remove their individual elements. 

# 4. Function calculate_total
def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total += item["price"] * item["qty"]
    
    # Apply discount %
    discount_amount = total * (cart["discount"] / 100)
    final_total = total - discount_amount
    return final_total


# 5. Demonstrate calling functions for two different customers
if __name__ == "__main__":
    print("--- Demonstrating Cart Independence ---")
    
    # Customer 1
    alice_cart = create_cart("Alice", discount=10)
    add_to_cart(alice_cart, "Laptop", 1000.0, 1)
    add_to_cart(alice_cart, "Wireless Mouse", 50.0, 2)
    
    # Customer 2
    bob_cart = create_cart("Bob") # Uses default discount of 0
    add_to_cart(bob_cart, "Coffee Maker", 80.0, 1)
    
    # Proving that the carts do not share items
    print(f"{alice_cart['owner']}'s Cart Items: {alice_cart['items']}")
    print(f"{bob_cart['owner']}'s Cart Items: {bob_cart['items']}")
    
    # Calculating totals
    print(f"\n{alice_cart['owner']}'s Total (after {alice_cart['discount']}% discount): ${calculate_total(alice_cart)}")
    print(f"{bob_cart['owner']}'s Total (after {bob_cart['discount']}% discount): ${calculate_total(bob_cart)}")
    
    # Demonstrating the tuple immutability rule
    my_price_tuple = (100.0, 'USD')
    update_price(my_price_tuple, 120.0)


# ==========================================
# Discussion Points (Answers)
# ==========================================
"""
1. Why is `discount=0` safe but `cart=[]` dangerous?
   - `0` is an integer, which is immutable. When evaluated, it points to a fixed value. If you 
     change the local variable `discount`, it just points to a new number (rebinding).
   - `[]` is a list, which is mutable. Modifying it (using `.append()`) changes the internal 
     state of that exact memory object, which affects all future calls relying on the default parameter.

2. What is the difference between rebinding and mutating?
   - Mutating changes the internal data/state of an existing object in memory (e.g., `my_list.append(5)`).
   - Rebinding changes the variable reference to point to a completely different object in memory 
     (e.g., `my_list = [5]`).

3. Which of these are mutable? — list, tuple, dict, set, str, int
   - Mutable: list, dict, set
   - Immutable: tuple, str, int

4. When you pass a list into a function and modify it, do changes reflect outside? Why?
   - Yes, changes do reflect outside. Python passes arguments by "object reference". This means 
     both the external variable and the internal function parameter are pointing to the exact same 
     list object in memory. Mutating the list inside the function changes the shared object.
"""