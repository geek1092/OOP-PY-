'''
class is like making methods to use for one's own convenience
it can be defined along with some nested functions which can be called with the class instance 
'''
class item:
    def total_price_calc(self,x,y):     #self is an extra parameter which is always needed with a class method, simple progs might work without it but keeping it is good practice
        return x*y

x = item()
x.price = int(input('enter the price: '))
x.number = int(input('enter the quantity: '))
print(x.total_price_calc(x.price,x.number))