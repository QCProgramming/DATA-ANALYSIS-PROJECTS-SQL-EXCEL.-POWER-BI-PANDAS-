"""
BUSINESS KPI ENGINE

Purpose:
Automatically determine
business type from dataset.
"""


def determine_business_type(df):

    columns = [

        column.lower()

        for column in df.columns

    ]

    sales_keywords = [

        "sales",
        "revenue",
        "price",
        "quantity",
        "order"

    ]

    marketing_keywords = [

        "campaign",
        "clicks",
        "impressions",
        "leads"

    ]

    finance_keywords = [

        "expense",
        "profit",
        "cost",
        "budget"

    ]

    hr_keywords = [

        "employee",
        "salary",
        "department"

    ]

    ecommerce_keywords = [

        "product",
        "customer",
        "cart",
        "purchase"

    ]

    if any(

        keyword in " ".join(columns)

        for keyword in sales_keywords

    ):

        return "Sales"

    elif any(

        keyword in " ".join(columns)

        for keyword in marketing_keywords

    ):

        return "Marketing"

    elif any(

        keyword in " ".join(columns)

        for keyword in finance_keywords

    ):

        return "Finance"

    elif any(

        keyword in " ".join(columns)

        for keyword in hr_keywords

    ):

        return "Human Resources"

    elif any(

        keyword in " ".join(columns)

        for keyword in ecommerce_keywords

    ):

        return "Ecommerce"

    return "General"