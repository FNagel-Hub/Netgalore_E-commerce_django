from django.conf import settings

from .models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)

        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}

        self.cart = cart

    def __iter__(self): 
        '''
        Iterate over the items in the cart and yield each item with its details.
        '''
        for p in self.cart.keys(): # Iterate over product IDs in the cart for the session
            self.cart[str(p)]["product"] = Product.objects.get(pk=p) # Fetch the product details from the database

        for item in self.cart.values(): # Iterate over the cart items
            item['total_price'] = int(item['product'].price * item['quantity']) / 100 # Calculate total price for each item in cents
            yield item

    def __len__(self):
        '''
        Return the total number of items in the cart.
        '''
        return sum(item['quantity'] for item in self.cart.values())
    
    def save(self):
        '''
        Save the cart to the session.
        '''
        self.session[settings.CART_SESSION_ID] = self.cart # Update the session with the current cart
        self.session.modified = True

    def add(self, product_id, quantity=1, update_quantity=False):
        '''
        Add a product to the cart or update its quantity if it already exists.
        '''
        product_id = str(product_id)
        if product_id not in self.cart:
            self.cart[product_id] = {"quantity": int(quantity), "id": product_id}

        if update_quantity:
            self.cart[product_id]["quantity"] += int(quantity)

            if self.cart[product_id]["quantity"] <= 0:
                del self.cart[product_id]

        self.save()

    def remove(self, product_id):
        ''' Remove a product from the cart.
        '''
        product_id = str(product_id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def clear(self):
        ''' Clear the cart.
        '''
        del self.session[settings.CART_SESSION_ID]
        self.session.modified = True

    def get_total_price(self):
        '''
        Calculate the total price of all items in the cart.
        '''
        for p in self.cart.keys():
            self.cart[str(p)]["product"] = Product.objects.get(pk=p)  # Fetch product details

        return int(sum(item['product'].price * item['quantity'] for item in self.cart.values())) / 100  # Calculate total price in dollars
