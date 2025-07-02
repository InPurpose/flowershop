from django.db import models
from django.contrib.auth.models import User

# class Order(models.Model):
#     customer = models.ForeignKey(User, on_delete=models.CASCADE)
#     flower_name = models.CharField(max_length=100)
#     quantity = models.PositiveIntegerField()
#     message = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Order #{self.id} by {self.customer.username}"


class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    order_id = models.PositiveIntegerField()
    # flower_name = models.CharField(max_length=100)
    # quantity = models.PositiveIntegerField()
    delivery_address = models.TextField(max_length=255, default='暂无地址')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.flower_name} x {self.quantity} for {self.customer.username}"

class OrderItems(models.Model):
    orderID = models.ForeignKey(Order,on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.orderID} : {self.item_name} x {self.quantity}"



