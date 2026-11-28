from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial=True
    dependencies=[migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[migrations.CreateModel(
        name="Prediction",
        fields=[
            ("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),
            ("created_at",models.DateTimeField(auto_now_add=True)),
            ("quantity",models.PositiveIntegerField()),
            ("unit_price",models.FloatField()),
            ("discount_percentage",models.FloatField()),
            ("customer_age",models.FloatField(blank=True,null=True)),
            ("delivery_days",models.FloatField(blank=True,null=True)),
            ("customer_rating",models.FloatField(blank=True,null=True)),
            ("inventory_level",models.FloatField(blank=True,null=True)),
            ("order_year",models.IntegerField()),
            ("customer_gender",models.CharField(max_length=30)),
            ("customer_segment",models.CharField(max_length=50)),
            ("sales_channel",models.CharField(max_length=50)),
            ("country",models.CharField(max_length=80)),
            ("region",models.CharField(max_length=100)),
            ("product_category",models.CharField(max_length=80)),
            ("product_subcategory",models.CharField(max_length=100)),
            ("payment_method",models.CharField(max_length=50)),
            ("shipping_method",models.CharField(max_length=50)),
            ("predicted_sales_amount",models.FloatField()),
            ("user",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="predictions",to=settings.AUTH_USER_MODEL)),
        ],
    )]
