from flask import Blueprint, render_template
from src.data_loader import get_sales_summary
from src.analyzer import calculate_total_revenue

main = Blueprint("main", __name__)

@main.route("/")
def dashboard():
    summary = get_sales_summary()
    revenue = calculate_total_revenue()

    return render_template(
        "dashboard.html",
        data=summary,
        revenue=revenue
    )