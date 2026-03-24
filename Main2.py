sellp = float(input("Enter your selling price of your product"))
cost = float(input("Enter the cost of making the product"))
profloss = sellp-cost
if profloss > 0 : 
    print(f"you are making a profit by {profloss}")
elif profloss == 0:
    print(f"You hit breakeven")
else :
    print(f"you are making a loss by {profloss*(-1)} ")

