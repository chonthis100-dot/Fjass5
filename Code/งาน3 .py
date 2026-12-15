income = float(input("รับค่าราบรับจากเงินขายสินค้า : "))
incomy = float(input("รับค่ารายรับอื่น ๆ : "))
out = float(input("รับค่ารายจ่ายวัตถุดิบ : "))
outy = float(input("รับค่ารายจ่ายอื่น ๆ : "))

i = income + incomy
m = out + outy

print (f"รวมรายรับ :{i:,.2f}บาท")
print (f"รวมรายจ่าย :{m:,.2f}บาท")

h = i - m
print (f"ยอดคงเหลือ :{h:,.2f}บาท")