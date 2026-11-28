from pathlib import Path
import joblib, pandas as pd
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Sum, Avg, Count
from django.shortcuts import render, redirect
from .forms import PredictionForm
from .models import Prediction

BASE_DIR=Path(__file__).resolve().parent.parent
MODEL_PATH=BASE_DIR/"ml"/"sales_amount_model.joblib"
BUNDLE=joblib.load(MODEL_PATH)
PIPELINE=BUNDLE["pipeline"]

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect("dashboard")
    else:
        form=UserCreationForm()
    return render(request,"registration/register.html",{"form":form})

@login_required
def dashboard(request):
    qs=Prediction.objects.filter(user=request.user)
    agg=qs.aggregate(total=Sum("predicted_sales_amount"), avg=Avg("predicted_sales_amount"), count=Count("id"))
    # Small dashboard dataset from CSV for business analytics
    df=pd.read_csv(BASE_DIR/"data"/"Sales_transactions_2022_2025.csv")
    total_sales=float(df["Sales_Amount"].sum())
    total_profit=float(df["Profit"].sum())
    orders=int(len(df))
    returns=int((df["Return_Flag"].astype(str).str.lower()=="yes").sum())
    monthly=df.groupby("Order_Year")["Sales_Amount"].sum().to_dict()
    categories=df.groupby("Product_Category")["Sales_Amount"].sum().sort_values(ascending=False).head(6).to_dict()
    context={"total_sales":total_sales,"total_profit":total_profit,"orders":orders,"returns":returns,
             "monthly":monthly,"categories":categories,"prediction_count":agg["count"] or 0,
             "prediction_total":agg["total"] or 0,"prediction_avg":agg["avg"] or 0}
    return render(request,"analytics/dashboard.html",context)

@login_required
def predict(request):
    if request.method=="POST":
        form=PredictionForm(request.POST)
        if form.is_valid():
            obj=form.save(commit=False)
            obj.user=request.user
            d=form.cleaned_data
            # Match training feature engineering. Order date is represented by order year;
            # month/weekday are set to neutral values because the form intentionally stays compact.
            row={
                "Quantity":d["quantity"],"Unit_Price":d["unit_price"],
                "Discount_Percentage":d["discount_percentage"],"Customer_Age":d["customer_age"],
                "Delivery_Days":d["delivery_days"],"Customer_Rating":d["customer_rating"],
                "Inventory_Level":d["inventory_level"],"Order_Year":d["order_year"],
                "Order_Month":6,"Order_DayOfWeek":2,
                "Customer_Gender":d["customer_gender"],"Customer_Segment":d["customer_segment"],
                "Sales_Channel":d["sales_channel"],"Country":d["country"],"Region":d["region"],
                "Product_Category":d["product_category"],"Product_Subcategory":d["product_subcategory"],
                "Payment_Method":d["payment_method"],"Shipping_Method":d["shipping_method"],
            }
            pred=float(PIPELINE.predict(pd.DataFrame([row]))[0])
            obj.predicted_sales_amount=round(pred,2)
            obj.save()
            return render(request,"analytics/prediction_result.html",{"prediction":obj})
    else:
        form=PredictionForm(initial={"order_year":2025,"quantity":1,"discount_percentage":0})
    return render(request,"analytics/predict.html",{"form":form})

@login_required
def history(request):
    predictions=Prediction.objects.filter(user=request.user).order_by("-created_at")
    return render(request,"analytics/history.html",{"predictions":predictions})

def about(request):
    return render(request,"analytics/about.html")
