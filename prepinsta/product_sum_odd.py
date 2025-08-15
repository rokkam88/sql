<!-- def product_sum_odd(num):
	product=1
	has_odd = False
for digit in str(num):
	d= int(digit)
	if d%2==1:
		product=product*d
		has_odd=True
  return product if has_odd else 0
print("output ::")
print(product_sum_odd(123456789))

 -->

 def product_sum_odd(num):
    product = 1
    has_odd = False
    for digit in str(num):
        d = int(digit)
        if d % 2 == 1:
            product *= d
            has_odd = True
    return product if has_odd else 0

print("Output ::")
print(product_sum_odd(123456789))  # Output: 945

