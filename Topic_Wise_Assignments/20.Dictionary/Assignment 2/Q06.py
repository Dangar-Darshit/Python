products = {"book" : 60, "pen":10, "pencil":5, "eraser":5}

inp = input("Enter product name you want to found: ")

print(products.get(inp, "Product Not Found"))