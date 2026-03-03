from src.data_loader import get_all_sales

def calculate_total_revenue():
    sales = get_all_sales()

    total = 0
    for row in sales:
        total += row.quantity * row.price

    return total 