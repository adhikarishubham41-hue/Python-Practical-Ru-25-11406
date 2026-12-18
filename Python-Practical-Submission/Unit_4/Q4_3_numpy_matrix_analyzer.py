# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 4 | Question: 4.3
"""30-day, four-store NumPy numerical matrix analyzer."""

import numpy as np

def main():
    np.random.seed(42)
    values = np.random.normal(loc=500, scale=100, size=120)
    values[5] = np.nan
    matrix = values.reshape(30, 4)
    weekly_view = matrix.reshape(3, 10, 4)

    print("Matrix shape:", matrix.shape, "Weekly view shape:", weekly_view.shape)
    print("Daily row sums:", np.nansum(matrix, axis=1))
    print("Store means:", np.nanmean(matrix, axis=0))
    print("Store standard deviations:", np.nanstd(matrix, axis=0))
    print("Best store index per day:", np.nanargmax(np.where(np.isnan(matrix), -np.inf, matrix), axis=1))
    print("Week 1, all stores:", weekly_view[0])
    print("Store 2, first 7 days:", matrix[:7, 1])

    threshold = np.nanpercentile(matrix, 90)
    outliers = matrix[matrix > threshold]
    print("90th percentile:", threshold, "| Outliers:", outliers)

    # Broadcasting: each store's daily value as a percentage of that day's total.
    daily_totals = np.nansum(matrix, axis=1, keepdims=True)
    shares = np.divide(matrix, daily_totals, out=np.zeros_like(matrix), where=daily_totals != 0) * 100
    print("Percentage share matrix (first 5 days):\n", np.round(shares[:5], 2))

    # Replace missing entries with the median of their corresponding store column.
    column_medians = np.nanmedian(matrix, axis=0)
    filled = np.where(np.isnan(matrix), column_medians, matrix)
    print("Column medians:", column_medians)
    print("Missing values after replacement:", np.isnan(filled).sum())
    print("Normalized/cleaned matrix shape:", filled.shape)

if __name__ == "__main__":
    main()
