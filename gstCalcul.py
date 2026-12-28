
def calc_gst(price):
    gst=price*0.18
    new_price=price + price*0.18
    print(gst)
    print(new_price)

#function call
calc_gst(100)
calc_gst(2850)