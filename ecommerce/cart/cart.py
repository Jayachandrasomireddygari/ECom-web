class Cart():

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')

        if not cart:
         cart = self.session['cart'] = {}

        self.cart = cart

def add(self, product, product_qty):
   product_id = str(product.id)


   if product_id in self.cart:
      self.cart[product_id]['qty'] = product_qty
   else:
      self.cart[product_id] = {'price' : str(product.price), 'qty': product_qty}

   self.session.modified = True
