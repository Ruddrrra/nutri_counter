SEED_FOODS = [
    # Proteins
    {"name": "Chicken Breast", "category": "Protein", "calories": 165, "protein": 31, "carbs": 0, "fat": 3.6, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Eggs", "category": "Protein", "calories": 155, "protein": 13, "carbs": 1.1, "fat": 11, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Salmon", "category": "Protein", "calories": 208, "protein": 20, "carbs": 0, "fat": 13, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Tuna (canned)", "category": "Protein", "calories": 116, "protein": 26, "carbs": 0, "fat": 1, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Greek Yogurt", "category": "Dairy", "calories": 59, "protein": 10, "carbs": 3.6, "fat": 0.4, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Cottage Cheese", "category": "Dairy", "calories": 98, "protein": 11, "carbs": 3.4, "fat": 4.3, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Turkey Breast", "category": "Protein", "calories": 135, "protein": 30, "carbs": 0, "fat": 1, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Tofu", "category": "Protein", "calories": 76, "protein": 8, "carbs": 1.9, "fat": 4.8, "fiber": 0.3, "serving_size": 100, "serving_unit": "g"},
    {"name": "Lentils (cooked)", "category": "Legumes", "calories": 116, "protein": 9, "carbs": 20, "fat": 0.4, "fiber": 7.9, "serving_size": 100, "serving_unit": "g"},
    {"name": "Black Beans", "category": "Legumes", "calories": 132, "protein": 8.9, "carbs": 24, "fat": 0.5, "fiber": 8.7, "serving_size": 100, "serving_unit": "g"},
    # Grains
    {"name": "Brown Rice", "category": "Grains", "calories": 216, "protein": 5, "carbs": 45, "fat": 1.8, "fiber": 3.5, "serving_size": 100, "serving_unit": "g"},
    {"name": "Oats", "category": "Grains", "calories": 389, "protein": 17, "carbs": 66, "fat": 7, "fiber": 10.6, "serving_size": 100, "serving_unit": "g"},
    {"name": "Whole Wheat Bread", "category": "Grains", "calories": 247, "protein": 13, "carbs": 41, "fat": 4.2, "fiber": 6, "serving_size": 100, "serving_unit": "g"},
    {"name": "Quinoa", "category": "Grains", "calories": 222, "protein": 8.1, "carbs": 39, "fat": 3.6, "fiber": 5, "serving_size": 100, "serving_unit": "g"},
    {"name": "Sweet Potato", "category": "Vegetables", "calories": 86, "protein": 1.6, "carbs": 20, "fat": 0.1, "fiber": 3, "serving_size": 100, "serving_unit": "g"},
    # Vegetables
    {"name": "Broccoli", "category": "Vegetables", "calories": 34, "protein": 2.8, "carbs": 7, "fat": 0.4, "fiber": 2.6, "serving_size": 100, "serving_unit": "g"},
    {"name": "Spinach", "category": "Vegetables", "calories": 23, "protein": 2.9, "carbs": 3.6, "fat": 0.4, "fiber": 2.2, "serving_size": 100, "serving_unit": "g"},
    {"name": "Avocado", "category": "Fruits", "calories": 160, "protein": 2, "carbs": 9, "fat": 15, "fiber": 6.7, "serving_size": 100, "serving_unit": "g"},
    {"name": "Banana", "category": "Fruits", "calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3, "fiber": 2.6, "serving_size": 100, "serving_unit": "g"},
    {"name": "Apple", "category": "Fruits", "calories": 52, "protein": 0.3, "carbs": 14, "fat": 0.2, "fiber": 2.4, "serving_size": 100, "serving_unit": "g"},
    {"name": "Blueberries", "category": "Fruits", "calories": 57, "protein": 0.7, "carbs": 14, "fat": 0.3, "fiber": 2.4, "serving_size": 100, "serving_unit": "g"},
    # Nuts & Fats
    {"name": "Almonds", "category": "Nuts", "calories": 579, "protein": 21, "carbs": 22, "fat": 50, "fiber": 12.5, "serving_size": 100, "serving_unit": "g"},
    {"name": "Peanut Butter", "category": "Nuts", "calories": 588, "protein": 25, "carbs": 20, "fat": 50, "fiber": 6, "serving_size": 100, "serving_unit": "g"},
    {"name": "Olive Oil", "category": "Fats", "calories": 884, "protein": 0, "carbs": 0, "fat": 100, "fiber": 0, "serving_size": 100, "serving_unit": "ml"},
    # Dairy
    {"name": "Whole Milk", "category": "Dairy", "calories": 61, "protein": 3.2, "carbs": 4.8, "fat": 3.3, "fiber": 0, "serving_size": 100, "serving_unit": "ml"},
    {"name": "Cheddar Cheese", "category": "Dairy", "calories": 402, "protein": 25, "carbs": 1.3, "fat": 33, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    # Snacks / Other
    {"name": "Dark Chocolate (70%)", "category": "Snacks", "calories": 598, "protein": 7.8, "carbs": 46, "fat": 43, "fiber": 10.9, "serving_size": 100, "serving_unit": "g"},
    {"name": "Whey Protein Powder", "category": "Supplements", "calories": 400, "protein": 80, "carbs": 10, "fat": 5, "fiber": 0, "serving_size": 100, "serving_unit": "g"},
    {"name": "Orange", "category": "Fruits", "calories": 47, "protein": 0.9, "carbs": 12, "fat": 0.1, "fiber": 2.4, "serving_size": 100, "serving_unit": "g"},
    {"name": "White Rice", "category": "Grains", "calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3, "fiber": 0.4, "serving_size": 100, "serving_unit": "g"},
]
