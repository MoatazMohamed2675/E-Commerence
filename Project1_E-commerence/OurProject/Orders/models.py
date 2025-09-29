from django.db import models
from Authentication.models import CustomUser
from django.db.models import Sum
from Products.models import Product

class Order(models.Model):
    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="orders", null=True, blank=True)  
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)
    email = models.EmailField(blank=True, null=True)
    status = models.CharField(max_length=100 , default="Pending")
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)  # New field

    def save(self, *args, **kwargs):
        # Calculate total_price from related OrderItems if they exist
        if self.pk:  # Only calculate if order already exists (has pk)
            total = self.orderitem_set.aggregate(Sum("total_price"))['total_price__sum'] or 0
            self.total_price = total
        super().save(*args, **kwargs)

    @classmethod
    def get_orders(cls):
        return cls.objects.all()
    
    @classmethod
    def get_order_by_id(cls, order_id):
        return cls.objects.get(id=order_id)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product_item = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)

    def save(self, *args, **kwargs):
        # Automatically calculate total_price for the item
        self.total_price = self.product_item.price * self.quantity
        super().save(*args, **kwargs)

    @classmethod
    def get_order_items(cls):
        return cls.objects.all()
    
    @classmethod
    def get_order_item_by_id(cls, order_item_id):
        return cls.objects.get(id=order_item_id)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product_item = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)



    @classmethod
    def get_order_items(cls):
        return cls.objects.all()
    
    @classmethod
    def get_order_item_by_id(cls, order_item_id):
        return cls.objects.get(id=order_item_id)
