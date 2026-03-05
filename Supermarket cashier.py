#entering products

def enterProducts():    #Func 1
#can input all the products bought one by one
#stores all the info into the dictionary called buying data and returned it back
    buyingData={}
    enterDetails=True
    while enterDetails:
        details=input('Press A to add product and Q to quit:')
        if details=='A':
            product=input('enter product:')
            quantity=int(input('enter quantity:'))
            buyingData.update({product:quantity})
        elif details=='Q':
            enterDetails=False
        else:
            print('Please select a correct option')
    return buyingData

#calculating price
def getPrice(product,quantity):     #Func 2
# give subtotal of a single product as per its price and quantity mentioned
#u can update the items and its price in the bottom list here
    priceData={
        'Biscuit':3,
        'chicken':5,
        'egg':1,
        'fish':14,
        'coke':2,
        'bread':2,
        'apple':3,
        'onion':3,
        'ginger':2,
        'pork ribs':15,
        'minced beef':13,
        'chicken breast':10
        }
    subtotal=priceData[product]*quantity
    print(product+':$'+ str(priceData[product])+'x'+str(quantity)+'='+str(subtotal))
    return subtotal

#calculating discount
def getDiscount(billAmount,membership):     #Func 3
#decide which discount is applicable
    discount=0
    if billAmount>=25:
        if membership=='Gold':
            billAmount=billAmount*0.80
            discount=20
        elif membership=='Silver':
            billAmount=billAmount*0.90
            discount=10
        elif membership=='Bronze':
            billAmount=billAmount*0.95
            discount=5
        print(str(discount)+'% off for'+membership+' '+' membership on total amount:$'+ str(billAmount))
    else:
        print('No discount on amount less than $25')
    return billAmount

#making bill
def makeBill(buyingData,membership):        #func 4
    billAmount=0
    for key,value in buyingData.items():
        billAmount+=getPrice(key,value)
    billAmount=getDiscount(billAmount, membership)
    print('The discounted amount is $'+str(billAmount))
    
buyingData=enterProducts()
membership=input('Enter customer membership:')
makeBill(buyingData, membership)