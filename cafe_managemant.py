import time
 
menu={"Chai": 20,
      "Coffee": 30,
      "Momo": 40,
      "Chowmein": 50,
      "Burger": 60,
      "Pasta": 70,
      "Pizza": 80,
      "Biryani": 90,
      "Salad": 100
}
print("Welcome to PyResturent")
print()
print("menu:\n Chai: 20\n Coffee: 30\n Momo: 40\n Chowmein: 50\n Burger: 60\n Pasta: 70\n Salad: 80\n Biryani: 90\n Salad: 100\n")
item=input("What do you like to eat, Sir ?\n")
order_total=0
if item in menu:
      order_total+=menu[item]
      print("Your order has taken.\nPlease wait....")
      time.sleep(5)
      print(f"Here is your {item}, Sir.\nHave a good day.")
else:
      print("Sorry! It's not available in the menu:")

another_order=input("Sir, do you want anything else ?(Yes/No)")
if another_order=='Yes':
      item_2=input("what else will you like to eat ?\n")
      if item_2 in menu:
          order_total+=menu[item_2]
          print(f'{item_2} is taken to your order.\nPlease Wait.......')
          time.sleep(10)
          print(f"Here is your {item_2}, Sir.\nHave a good day.")
      else:
            print("Sorry! It's not available in the menu:")
print()
print(f"Your bill of {order_total} Rupees is here.")
