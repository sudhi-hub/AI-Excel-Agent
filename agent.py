import pandas as pd
import os


def analyze_excel(file_path, question):
    """
    Analyze the uploaded Excel file based on the user's question.
    """

    try:
        # Read Excel
        df = pd.read_excel(file_path)

        question_lower = question.lower()

        # Basic information
        if "how many orders" in question_lower or "number of orders" in question_lower:
            return {
                "answer": f"There are {len(df)} orders in the Excel file.",
                "data": [{"total_orders": len(df)}]
            }

        if "how many customers" in question_lower or "number of customers" in question_lower:
            if "Customer" in df.columns:
                count = df["Customer"].nunique()
            else:
                count = len(df)

            return {
                "answer": f"There are {count} unique customers.",
                "data": [{"total_customers": int(count)}]
            }

        # Total sales
        if "total sales" in question_lower or "total revenue" in question_lower:
            if "Total_Sales" in df.columns:
                total = df["Total_Sales"].sum()

                return {
                    "answer": f"The total sales are ₹{total:,.2f}.",
                    "data": [{"total_sales": float(total)}]
                }

        # Highest selling product
        if (
            "highest sales" in question_lower
            or "top product" in question_lower
            or "best selling product" in question_lower
        ):
            if "Product" in df.columns and "Total_Sales" in df.columns:

                product_sales = (
                    df.groupby("Product")["Total_Sales"]
                    .sum()
                    .sort_values(ascending=False)
                )

                product = product_sales.index[0]
                sales = product_sales.iloc[0]

                return {
                    "answer": f"The top product is {product} with sales of ₹{sales:,.2f}.",
                    "data": [
                        {
                            "Product": product,
                            "Total_Sales": float(sales)
                        }
                    ]
                }

        # Total quantity
        if "total quantity" in question_lower or "quantity sold" in question_lower:
            if "Quantity" in df.columns:
                total_quantity = df["Quantity"].sum()

                return {
                    "answer": f"The total quantity sold is {int(total_quantity)}.",
                    "data": [{"total_quantity": int(total_quantity)}]
                }

        # Sales by category
        if "sales by category" in question_lower:
            if "Category" in df.columns and "Total_Sales" in df.columns:

                result = (
                    df.groupby("Category")["Total_Sales"]
                    .sum()
                    .reset_index()
                )

                return {
                    "answer": "Here is the sales breakdown by category.",
                    "data": result.to_dict(orient="records")
                }

        # Product list
        if "products" in question_lower:
            if "Product" in df.columns:

                products = df["Product"].unique().tolist()

                return {
                    "answer": "The products in the Excel file are:",
                    "data": [{"Product": p} for p in products]
                }

        # General fallback
        return {
            "answer": (
                "I can analyze orders, customers, products, "
                "quantity, sales and categories. "
                "Please ask a question related to the Excel data."
            ),
            "data": []
        }

    except Exception as e:

        return {
            "answer": f"Error analyzing Excel file: {str(e)}",
            "data": []
        }