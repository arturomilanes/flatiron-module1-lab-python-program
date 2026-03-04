
pizza_size = input("What size of Pizza would you like? small or large: ")
toppings = input("Enter toppings separated by comma: ").split(',')
delivery_distance = int(input("How far are you in miles? "))


def pizza_order_cost(pizza_size, toppings, delivery_distance):
    
    pizza_cost = pizza_size_cost(pizza_size)

    toppings_cost = total_toppings_cost(toppings)

    delivery_cost = total_delivery_fee(delivery_distance)

    total_cost = pizza_cost + toppings_cost + delivery_cost

    return f"The total cost for your pizza is: {total_cost}"



def pizza_size_cost(pizza_size):
    if str.upper(pizza_size) == "LARGE":
        return 12
    elif str.upper(pizza_size) == "SMALL":
        return 8
    else:
        raise ValueError(f"Invalid pizza size: {pizza_size}. Write either large or small")

def total_toppings_cost(toppings):
    
    toppings = [topping.strip() for topping in toppings if topping.strip() != ""]
    
    return len(toppings)

def total_delivery_fee(delivery_distance):
    base_cost = 2
    if delivery_distance < 0:
        raise ValueError(f"Distance cannot be negative")
    elif delivery_distance <= 5:
        return base_cost
    else:
        return base_cost + (delivery_distance - 5)
    

print(pizza_order_cost(pizza_size, toppings, delivery_distance))