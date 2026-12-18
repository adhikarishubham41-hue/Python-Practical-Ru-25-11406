# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 5 | Question: 5.1
"""Sales data cleaning, Series arithmetic, alignment and aggregation."""

import pandas as pd
import numpy as np

def main():
    rows = [
        [1001,"2026-01-02","North","Tech","Mouse",2,500],
        [1002,"2026-01-03","South","Office","Chair",1,2500],
        [1003,"2026-01-04","East","Tech","Keyboard",3,800],
        [1004,"2026-01-05","West","Office","Desk",1,5000],
        [1005,"2026-01-06","North","Tech","Monitor",2,7000],
        [1006,"2026-01-07","South","Office","Pen",10,20],
        [1007,"2026-01-08","East","Tech","Webcam",2,1500],
        [1008,"2026-01-09","West","Office","Lamp",3,600],
        [1009,"2026-01-10","North","Tech","Speaker",1,2200],
        [1010,"2026-01-11","South","Office","Notebook",5,100],
        [1011,"2026-01-12","East","Tech","SSD",1,4500],
        [1012,"2026-01-13","West","Office","Table",1,3500],
        [1013,"2026-01-14","North","Tech","Mouse",4,500],
        [1014,"2026-01-15","South","Office","Stapler",2,300],
        [1015,"2026-01-16","East","Tech","Headset",2,1800],
        [1015,"2026-01-16","East","Tech","Headset",2,1800],
        [1003,"2026-01-04","East","Tech","Keyboard",3,800],
    ]
    columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
    df = pd.DataFrame(rows, columns=columns)
    df.loc[2, "Units_Sold"] = np.nan
    df.loc[7, "Unit_Price"] = np.nan
    df.loc[10, "Region"] = np.nan
    print("Original rows:", len(df))
    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Date"] = pd.to_datetime(df["Date"])

    units = df["Units_Sold"]
    prices = df["Unit_Price"]
    # Series are aligned by index; both share the DataFrame's index.
    df["Total_Sales"] = units.mul(prices)
    print("\nCleaned data:\n", df.to_string(index=False))
    print("\nloc selection (North region):\n", df.loc[df["Region"] == "North", ["Order_ID","Product","Total_Sales"]])
    print("\niloc first five rows:\n", df.iloc[:5])
    print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nDescribe:\n", df.describe(include="all"))
    df.to_csv("cleaned_sales.csv", index=False)

if __name__ == "__main__":
    main()
