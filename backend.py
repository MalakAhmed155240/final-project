#انشاء القائمة
products = [["1",20], ["2",30], ["3",40], ["4",50], ["5",60]]

# عرض المنتجات
for i in range(5):
    print(products[i][0])

#ادخال رقم المنتج
num = int(input("Enter the product number:  "))

#اظهار سعر المنتج مع الضريبة 
if num  >= 1 and num <= 5:
    price = products[num-1][1]
    total = price * 1.15
    print("price with tax", total,'SAR')
else:
    print("The product number is incorrect")

