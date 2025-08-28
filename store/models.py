from django.contrib.auth.models import User
from django.db import models
from statistics import mode
from django.core.files import File

from io import BytesIO
from PIL import Image

class Category(models.Model):
    """
    Model to store product categories.
    """
    title = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.title
    
class Product(models.Model):
    """
    Model to store product information.
    """
    DRAFT = 'draft'
    AWAITING_APPROVAL = 'awaitingapproval'
    ACTIVE = 'active'
    INACTIVE = 'inactive'

    STATUS_CHOICES = [
        (DRAFT, 'Draft'),
        (AWAITING_APPROVAL, 'Awaiting Approval'),
        (ACTIVE, 'Active'),
        (INACTIVE, 'Inactive'),
    ]

    user = models.ForeignKey(User, related_name='products', on_delete=models.CASCADE)   
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    title = models.CharField(max_length=75)
    slug = models.SlugField(max_length=75)
    description = models.TextField(blank=True)
    price = models.IntegerField()
    image = models.ImageField(upload_to='uploads/products/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='uploads/products/thumbnails/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=ACTIVE)

    class Meta:
        ordering = ['-created_at',]

    def __str__(self):
        return self.title
    
    def get_display_price(self):
        """
        Returns the price formatted as a string with a dollar sign.
        """
        return self.price / 100
    
    def get_thumbnail(self):
        """
        Returns the thumbnail image if it exists, otherwise returns the original image.
        """
        if self.thumbnail:
            return self.thumbnail.url
        else:
            if self.image:
                self.thumbnail = self.make_thumbnail(self.image)    
                self.save()

                return self.thumbnail.url
            else:
                return 'https://via.placeholder.com/300x300.png?text=No+Image'

    def make_thumbnail(self, image, size=(300, 300)):
        """
        Creates a thumbnail of the given image.
        """
        img = Image.open(image)
        img.convert('RGB')
        img.thumbnail(size)

        thumb_io = BytesIO()
        img.save(thumb_io, format='JPEG', quality=85)
        name = image.name.replace('uploads/products/images/', '')
        thumbnail = File(thumb_io, name=name)

        return thumbnail
    
class Order(models.Model):
    """Model to store order information.
    """
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    paid_amount = models.IntegerField(blank=True, null=True)
    is_paid = models.BooleanField(default=False)
    vendor_id = models.IntegerField(blank=True, null=True)
    created_by = models.ForeignKey(User, related_name='orders', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
