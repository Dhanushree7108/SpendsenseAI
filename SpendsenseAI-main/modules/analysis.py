import pandas as pd


def create_dataframe(data):

    if not data:
        return pd.DataFrame(
            columns=[
                "Date",
                "Merchant",
                "Amount",
                "Category"
            ]
        )

    df = pd.DataFrame(data)

    df.rename(
        columns={
            "date": "Date",
            "merchant": "Merchant",
            "amount": "Amount",
            "category": "Category"
        },
        inplace=True
    )

    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    df = df.fillna("")

    return df


def expense_summary(df):

    if df.empty:

        return {
            "total": 0,
            "transactions": 0,
            "top_category": "-",
            "top_merchant": "-"
        }

    total = df["Amount"].sum()

    transactions = len(df)

    top_category = (
        df.groupby("Category")["Amount"]
        .sum()
        .idxmax()
    )

    top_merchant = (
        df.groupby("Merchant")["Amount"]
        .sum()
        .idxmax()
    )

    return {

        "total": total,

        "transactions": transactions,

        "top_category": top_category,

        "top_merchant": top_merchant

    }


def category_summary(df):

    if df.empty:
        return pd.DataFrame()

    return (

        df

        .groupby("Category")["Amount"]

        .sum()

        .reset_index()

        .sort_values(
            by="Amount",
            ascending=False
        )

    )


def generate_insights(df):

    if df.empty:

        return [
            "No transactions found."
        ]

    insights = []

    total = df["Amount"].sum()

    top_category = (

        df

        .groupby("Category")["Amount"]

        .sum()

        .idxmax()

    )

    top_amount = (

        df

        .groupby("Category")["Amount"]

        .sum()

        .max()

    )

    merchant = (

        df

        .groupby("Merchant")["Amount"]

        .sum()

        .idxmax()

    )

    biggest = df.loc[
        df["Amount"].idxmax()
    ]

    insights.append(

        f"💰 Total spending: ₹{total:.2f}"

    )

    insights.append(

        f"📂 Highest spending category: {top_category} (₹{top_amount:.2f})"

    )

    insights.append(

        f"🏪 Most expensive merchant: {merchant}"

    )

    insights.append(

        f"💳 Largest transaction: ₹{biggest['Amount']} at {biggest['Merchant']}"

    )

    insights.append(

        f"🧾 Total transactions: {len(df)}"

    )

    return insights