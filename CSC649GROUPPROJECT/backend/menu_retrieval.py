
import pandas as pd
import re

from pathlib import Path


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MENU_CSV_PATH = BASE_DIR / "data" / "restaurant_menu.csv"


# ==========================================
# 2. LOAD MENU DATASET
# ==========================================

def load_menu():

    if not MENU_CSV_PATH.exists():
        raise FileNotFoundError(
            f"Menu dataset not found: {MENU_CSV_PATH}"
        )

    df = pd.read_csv(MENU_CSV_PATH)

    required_columns = [
        "food_id",
        "food_name",
        "category",
        "price_RM",
        "ingredients",
        "description",
        "spicy_level",
        "dietary_type"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing menu column: {column}"
            )

    df["price_RM"] = pd.to_numeric(
        df["price_RM"], errors="coerce"
    )

    return df.dropna(
        subset=["food_name", "price_RM"]
    )


# ==========================================
# 3. RETRIEVE MENU ITEMS
# ==========================================

def retrieve_menu_items(question, limit=15):

    df = load_menu()

    question_lower = question.lower()

    # --------------------------------------
    # A. FILTER BY BUDGET
    # --------------------------------------

    budget_match = re.search(
        r"(?:under|below|less than|within|maximum|max|budget of)\s*rm?\s*(\d+(?:\.\d+)?)",
        question_lower
    )

    if not budget_match:
        budget_match = re.search(
            r"rm\s*(\d+(?:\.\d+)?)",
            question_lower
        )

    if budget_match:

        budget = float(budget_match.group(1))

        df = df[df["price_RM"] <= budget]

    # --------------------------------------
    # B. FILTER BY DIETARY TYPE
    # --------------------------------------

    if "vegetarian" in question_lower:
        df = df[
            df["dietary_type"].str.lower() == "vegetarian"
        ]

    elif "non-vegetarian" in question_lower:
        df = df[
            df["dietary_type"].str.lower() == "non-vegetarian"
        ]

    # --------------------------------------
    # C. FILTER BY SPICY LEVEL
    # --------------------------------------
    # Exclude drinks when the user asks for food
    if "food" in question_lower or "eat" in question_lower:
        df = df[df["category"].str.lower() != "minuman"]

    elif "not spicy" in question_lower or "no spicy" in question_lower:
        df = df[
            df["spicy_level"].str.lower() == "not spicy"
        ]

    elif "mild" in question_lower:
        df = df[
            df["spicy_level"].str.lower() == "mild"
        ]

    elif "medium spicy" in question_lower:
        df = df[
            df["spicy_level"].str.lower() == "medium"
        ]

    elif "very spicy" in question_lower or "hot" in question_lower:
        df = df[
            df["spicy_level"].str.lower() == "hot"
        ]

    # --------------------------------------
    # D. FILTER BY FOOD CATEGORY
    # --------------------------------------

    categories = [
        "tomyam",
        "nasi goreng",
        "mi dan bihun",
        "lauk sampingan",
        "nasi",
        "minuman"
    ]

    for category in categories:

        if category in question_lower:

            df = df[
                df["category"].str.lower() == category
            ]

            break

    # --------------------------------------
    # E. FILTER BY INGREDIENT / FOOD TYPE
    # --------------------------------------

    ingredients = [
        "chicken",
        "ayam",
        "beef",
        "daging",
        "seafood",
        "prawns",
        "udang",
        "squid",
        "sotong",
        "fish",
        "ikan",
        "egg",
        "telur",
        "mushroom",
        "cendawan",
        "vegetable",
        "sayur"
    ]

    selected_ingredients = [
        item for item in ingredients
        if re.search(
            r"\b" + re.escape(item) + r"\b",
            question_lower
        )
    ]

    if selected_ingredients:

        # Match at least one requested ingredient
        pattern = "|".join(
            re.escape(item)
            for item in selected_ingredients
        )

        df = df[
            df["ingredients"].str.contains(
                pattern,
                case=False,
                na=False,
                regex=True
            )
            |
            df["food_name"].str.contains(
                pattern,
                case=False,
                na=False,
                regex=True
            )
        ]

    # --------------------------------------
    # F. SORT AND RETURN RESULTS
    # --------------------------------------

    df = df.sort_values(
        by="price_RM"
    )

    return df.head(limit).to_dict(
        orient="records"
    )


# ==========================================
# 4. TEST MENU RETRIEVAL
# ==========================================

if __name__ == "__main__":

    while True:

        question = input(
            "\nAsk about the menu (type 'exit' to stop): "
        ).strip()

        if question.lower() == "exit":
            break

        results = retrieve_menu_items(question)

        print("\nRelevant menu items:")

        if not results:
            print("No matching menu items found.")
            continue

        for item in results:

            print(
                f"\n{item['food_name']} "
                f"- RM{item['price_RM']:.2f}"
            )

            print(f"Category: {item['category']}")
            print(f"Ingredients: {item['ingredients']}")
            print(f"Spicy level: {item['spicy_level']}")
            print(f"Dietary type: {item['dietary_type']}")
