def get_recommendation(risk_score):

    if risk_score >= 75:

        diet = [
            "Oats",
            "Green Vegetables",
            "Brown Rice",
            "Low Glycemic Fruits",
            "Plenty of Water"
        ]

        exercise = [
            "30-Minute Walk",
            "Cycling",
            "Light Cardio",
            "Stretching"
        ]

    elif risk_score >= 50:

        diet = [
            "Whole Grains",
            "Salads",
            "Vegetables",
            "Fresh Fruits"
        ]

        exercise = [
            "20-Minute Walk",
            "Yoga",
            "Basic Exercises"
        ]

    else:

        diet = [
            "Balanced Diet",
            "Fruits",
            "Vegetables"
        ]

        exercise = [
            "Daily Walking",
            "Regular Physical Activity"
        ]

    return diet, exercise


diet, exercise = get_recommendation(82)

print("\nDiet Plan:")
for item in diet:
    print("-", item)

print("\nExercise Plan:")
for item in exercise:
    print("-", item)