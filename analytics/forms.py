from django import forms
from datetime import date
from .models import Prediction

class PredictionForm(forms.ModelForm):
    class Meta:
        model=Prediction
        exclude=["user","created_at","predicted_sales_amount"]
        widgets={
            "quantity":forms.NumberInput(attrs={"min":1,"class":"input"}),
            "unit_price":forms.NumberInput(attrs={"step":"0.01","class":"input"}),
            "discount_percentage":forms.NumberInput(attrs={"step":"0.1","min":0,"max":100,"class":"input"}),
            "customer_age":forms.NumberInput(attrs={"step":"1","class":"input"}),
            "delivery_days":forms.NumberInput(attrs={"step":"1","class":"input"}),
            "customer_rating":forms.NumberInput(attrs={"step":"0.1","min":1,"max":5,"class":"input"}),
            "inventory_level":forms.NumberInput(attrs={"step":"1","class":"input"}),
            "order_year":forms.NumberInput(attrs={"min":2022,"max":2030,"class":"input"}),
        }
        labels={"unit_price":"Unit Price ($)","discount_percentage":"Discount (%)","order_year":"Order Year"}
