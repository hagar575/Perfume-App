from django.db import models
from django.contrib.auth.models import User
    
# To add phone number to the user's account
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Perfume(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=10, choices=[
        ('Women', 'Women'),
        ('Men', 'Men'),
        ('Unisex', 'Unisex')
        ])
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    images = models.ImageField(upload_to='perfume_images/', blank=True, null=True) #i will explain this later
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE) 

    def __str__(self):
        return self.name
    
class Review(models.Model):
    rate = models.DecimalField(max_digits=2, decimal_places=1)
    comment = models.TextField()
    posted_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='review_images/', blank=True, null=True)
    perfume = models.ForeignKey(Perfume, on_delete=models.RESTRICT)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f'Reviewed by {self.user.username}'

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=25, choices=[
        ('Pending', 'Pending'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled')
    ])
    address = models.TextField()

    def __str__(self):
        return f'Order {self.id} by {self.user.username} - {self.status}'

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    quantity = models.PositiveIntegerField(default=1)
    item = models.ForeignKey(Perfume, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)

    
    

    



