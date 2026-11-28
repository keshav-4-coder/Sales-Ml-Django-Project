from django.core.management.base import BaseCommand
from pathlib import Path
import pandas as pd
from analytics.models import Prediction
from django.contrib.auth.models import User

class Command(BaseCommand):
    help="Validate that the supplied sales CSV can be loaded and summarize it."
    def handle(self,*args,**options):
        path=Path("data/Sales_transactions_2022_2025.csv")
        df=pd.read_csv(path)
        self.stdout.write(self.style.SUCCESS(
            f"Loaded {len(df):,} transactions, {df.shape[1]} columns. "
            f"Sales=${df.Sales_Amount.sum():,.2f}, Profit=${df.Profit.sum():,.2f}"
        ))
