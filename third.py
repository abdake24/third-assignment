def calculate_discount(price,discount_percent):
  if discount_percent >= 20:
    return price
  else:
    return price - price * discount_percent / 100
def main():
  user_price = int(input("enter the price of the object"))
  user_discount = input("enter the discount perdent")
  discount_percentage = user_discount.replace("%", "")
  main_percent = int(discount_percentage)
  final_price = calculate_discount(user_price, main_percent)
  print(final_price)

if __name__ == "__main__":
    main()