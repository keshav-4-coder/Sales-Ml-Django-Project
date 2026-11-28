from django.contrib import admin
from .models import Prediction
@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display=("user","created_at","quantity","unit_price","discount_percentage","predicted_sales_amount")
    list_filter=("customer_segment","sales_channel","product_category","order_year")
    search_fields=("user__username","country","product_category")
