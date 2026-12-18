# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 5 | Question: 5.3
"""Executive 2x2 business analytics dashboard using Matplotlib OO API."""

import numpy as np
import matplotlib.pyplot as plt

def main():
    months = np.array(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
    revenue = np.array([120,128,135,132,145,151,160,158,172,180,188,205]) * 1000
    expenses = np.array([82,85,88,90,94,96,101,103,108,112,115,122]) * 1000
    ad_spend = np.array([8,9,10,9,11,12,13,12,14,15,16,18]) * 1000
    profit = revenue - expenses
    categories = ["Electronics","Office","Lifestyle","Accessories"]
    category_sales = [520000, 390000, 275000, 190000]
    np.random.seed(7)
    order_values = np.random.gamma(shape=2.5, scale=180, size=250)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    ax1, ax2, ax3, ax4 = axes.flat

    ax1.plot(months, revenue, marker="o", label="Revenue")
    ax1.plot(months, expenses, marker="s", label="Expenses")
    ax1.set_title("Monthly Revenue vs Expenses"); ax1.set_ylabel("Amount (₹)")
    ax1.tick_params(axis="x", rotation=35); ax1.grid(alpha=0.3); ax1.legend()

    ax2.scatter(ad_spend, profit, label="Monthly data")
    ax2.set_title("Advertising Spend vs Profit"); ax2.set_xlabel("Ad spend (₹)")
    ax2.set_ylabel("Profit (₹)"); ax2.grid(alpha=0.3); ax2.legend()

    ax3.bar(categories, category_sales, label="Category sales")
    ax3.set_title("Category-wise Sales"); ax3.set_ylabel("Sales (₹)")
    ax3.tick_params(axis="x", rotation=20); ax3.grid(axis="y", alpha=0.3); ax3.legend()

    ax4.hist(order_values, bins=18, edgecolor="black", label="Orders")
    ax4.set_title("Order Value Distribution"); ax4.set_xlabel("Order value (₹)")
    ax4.set_ylabel("Frequency"); ax4.grid(axis="y", alpha=0.3); ax4.legend()

    fig.suptitle("Executive Business Analytics Dashboard", fontsize=16)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig("dashboard.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Saved dashboard.png")

if __name__ == "__main__":
    main()
