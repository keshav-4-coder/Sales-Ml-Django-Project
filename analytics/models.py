from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="predictions")
    created_at=models.DateTimeField(auto_now_add=True)
    quantity=models.PositiveIntegerField()
    unit_price=models.FloatField()
    discount_percentage=models.FloatField()
    customer_age=models.FloatField(null=True,blank=True)
    delivery_days=models.FloatField(null=True,blank=True)
    customer_rating=models.FloatField(null=True,blank=True)
    inventory_level=models.FloatField(null=True,blank=True)
    order_year=models.IntegerField()
    customer_gender=models.CharField(max_length=30)
    customer_segment=models.CharField(max_length=50)
    sales_channel=models.CharField(max_length=50)
    country=models.CharField(max_length=80)
    region=models.CharField(max_length=100)
    product_category=models.CharField(max_length=80)
    product_subcategory=models.CharField(max_length=100)
    payment_method=models.CharField(max_length=50)
    shipping_method=models.CharField(max_length=50)
    predicted_sales_amount=models.FloatField()
    def __str__(self):
        return f"{self.user.username} - {self.predicted_sales_amount:.2f}"
