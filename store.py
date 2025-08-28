store = {
	"laptop": {"price": 40000, "quantity": 5},
	"mouse": {"price": 2000, "quantity": 10},
	"headphone": {"price": 4000, "quantity": 20}
	}

def start():
    while True:
        print('''
        1. add product
        2. update stock
        3. buy product
        4. display items in store
        5. most expensive product
        6. total product in store
        ''')
        user_choice = int(input(""))
        if user_choice == 1:
            name = input("Enter product name: ")
            price = int(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            add_product(store, name, price, quantity)
        
        elif user_choice == 2:
            name = input("name of product you want to add: ")
            quantity = int(input("enter quantity of product: "))
            update_stock(store, name, quantity)
	
        elif user_choice == 3:
            name = input("name of product you want to buy: ")
            quantity = int(input("quantity of product you want: "))
            sell_product(store, name, quantity)

        elif user_choice == 4:
            display_inventory(store)

        elif user_choice == 5:
            most_expensive_product(store)

        elif user_choice == 6:
            total_potential_value(store)

# function to add product
def add_product(store, name, price, quantity):
    if name in store:
	    #price = int(input("Enter product price: "))
	    #quantity = int(input("Enter product quantity"))
	    print("product Already exist")
    else:
	    store[name] = {"price": price, "quantity": quantity}
	    print(f"{name} is added successful")


# function to update stock
def update_stock(store, name, quantity):
    if name in store:
	    store[name]['quantity'] = quantity
	    print(f"{name} {quantity} has been update")
    else:
	    print(f"{name} is not in store you can add it")

# function that sells to customer
def sell_product(store, name, quantity):
    if name in store:
	    if store[name]["quantity"] >= quantity:
	        store[name]["quantity"] -= quantity
	        price = (store[name]["price"] * quantity)
	        print(f"you have successfuly purchase your {name}")
	        print(f"your amount to pay is {price}")
	    
	    else:
	        quantity > store[name]['quantity']
	        reduce_quantity = int(input("reduce quantity: "))
	        if reduce_quantity <= store[name]['quantity']:
	            print(f"you have successfuly purchase your {name}")
	            price = ((store[name]["price"] * reduce_quantity))
	            print(f"your amount to pay is {price}")
	        else:
	            print("insufficient quantity")
    else:
	    print(f"{name} is out of stock")

# fuction to display inventory
def display_inventory(store):
    print(store)
    print(f"items in store is {len(store)}")


# function to display most expensive product
def most_expensive_product(store):
    price_list = []
    for item in store:
	    most = store[item]['price']
	    price_list.append(most)
    #print(price_list)
    most_expensive = price_list[0]
    for price in price_list:
	    if price > most_expensive:
		    most_expensive = price
    print(most_expensive)

# function to calculate all prices in store
def total_potential_value(store):
    total = 0
    for items in store:
	    price = store[items]['price']
	    quantity = store[items]['quantity']
	    total += price * quantity
    print(total)
start()
