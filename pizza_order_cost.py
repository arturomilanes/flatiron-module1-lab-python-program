
#get input size of pizza from user 
pizza_size = input("What size of Pizza would you like? small or large: ")

#get input list of toppings from user
# split toppings by commas 
toppings = input("Enter toppings separated by comma: ").split(',')

#get input distance from user
delivery_distance = int(input("How far are you in miles? "))

#main function to calculate total cost
def pizza_order_cost(pizza_size, toppings, delivery_distance):
    #call the pizza size cost function to calculate the cost of pizza
    pizza_cost = pizza_size_cost(pizza_size)

    #call the total toppings cost function to calculate the cost of toppings
    toppings_cost = total_toppings_cost(toppings)

    #call the total delivery fee function to calculate the dellivery fee
    delivery_cost = total_delivery_fee(delivery_distance)

    #calculate the total cost
    total_cost = pizza_cost + toppings_cost + delivery_cost

    #return total cost with message to user
    return f"The total cost for your pizza is: {total_cost}"

#function to calculate the cost of pizza
def pizza_size_cost(pizza_size):
    #set parameter value to uppercase letters 
    size = str.upper(pizza_size)

    #compare size. if large return 12
    if size == "LARGE":
        return 12
    #compare size. if small return 8
    elif size == "SMALL":
        return 8
    else:
        #send error message if invalid size, and instruct user to input correct value
        raise ValueError(f"Invalid pizza size: {pizza_size}. Write either large or small")

#function to calculate the cost of toppings
def total_toppings_cost(toppings):
    #remove any empty values in array to remove false additions
    toppings = [topping.strip() for topping in toppings if topping.strip() != ""]
    
    #return amount of toppings since cost is $1 per topping
    return len(toppings)

#function to calculate the delivery fee based on distance
def total_delivery_fee(delivery_distance):
    #base cost is $2 for the first 5 miles
    base_cost = 2

    #send error message if value is negative
    if delivery_distance < 0:
        raise ValueError(f"Distance cannot be negative")
    #return 0 if distance is 0 (order for pickup)
    elif delivery_distance == 0:
        return 0
    #return base cost for 1 to 5 miles distance
    elif delivery_distance <= 5:
        return base_cost
    #return base cost plus extra $1 per additional mile
    else:
        return base_cost + (delivery_distance - 5)
    
#call main function and display the result.
print(pizza_order_cost(pizza_size, toppings, delivery_distance))