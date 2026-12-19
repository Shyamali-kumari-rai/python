order_size = "Medium"
extra_shot = False

if extra_shot:
    coffee = order_size + "coffee with an extrs shot"
else:
    coffee = order_size + "coffee"
print("order:", coffee)