# Brute Force Meal Planning - fitness-based version
# Uses the same scoring formula as the Genetic Algorithm and MILP.

import csv
from itertools import combinations
import time
from pathlib import Path
import sys

# Find the main project folder, regardless of where Terminal is opened
project_folder = Path(__file__).resolve().parent

# Use the normal dataset unless a different CSV is supplied in Terminal
csv_file = Path(sys.argv[1]) if len(sys.argv) > 1 else project_folder / "meal_planning_main_input.csv"

start_time = time.perf_counter()

# STEP 1: Read the food data
food_items = []
with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        food_items.append(row)

# STEP 2: Generate all possible combinations of foods
all_combinations = []
for number in range(1, len(food_items) + 1):
    for combination in combinations(food_items, number):
        all_combinations.append(combination)

# STEP 3: Store totals for each meal (same structure as the original)
cost_list = []
calories_list = []
fat_list = []
carbs_list = []
protein_list = []
meal_items = {}

# STEP 4: Calculate totals for every valid meal
meal_id = 1
for combination in all_combinations:
    if len(combination) < 3:
        continue

    total_cost = 0.0
    total_calories = 0.0
    total_fat = 0.0
    total_carbs = 0.0
    total_protein = 0.0

    for food in combination:
        total_cost += float(food["cost_usd"])
        total_calories += float(food["calories"])
        total_fat += float(food["fat_g"])
        total_carbs += float(food["carbs_g"])
        total_protein += float(food["protein_g"])

    cost_list.append([meal_id, total_cost])
    calories_list.append([meal_id, total_calories])
    fat_list.append([meal_id, total_fat])
    carbs_list.append([meal_id, total_carbs])
    protein_list.append([meal_id, total_protein])
    meal_items[meal_id] = combination
    meal_id += 1

# STEP 5: Calculate the normalization values from the SAME input dataset
# These match calculate_fitness() in MealPlanning_GA.py and the MILP model.
max_cost = sum(float(food["cost_usd"]) for food in food_items)
max_protein = sum(float(food["protein_g"]) for food in food_items)

max_calorie_deviation = max(
    665, sum(float(food["calories"]) for food in food_items) - 665
)
max_fat_deviation = max(
    20, sum(float(food["fat_g"]) for food in food_items) - 20
)
max_carb_deviation = max(
    65, sum(float(food["carbs_g"]) for food in food_items) - 65
)

if max_cost <= 0 or max_protein <= 0:
    raise ValueError("Input foods must have a positive total cost and protein.")

# STEP 6: Give every meal a fitness score, instead of category ranking points
meal_scores = {}
weight = 0.20

for index in range(len(cost_list)):
    meal_id = cost_list[index][0]
    total_cost = cost_list[index][1]
    total_calories = calories_list[index][1]
    total_fat = fat_list[index][1]
    total_carbs = carbs_list[index][1]
    total_protein = protein_list[index][1]

    cost_score = total_cost / max_cost
    calorie_score = abs(total_calories - 665) / max_calorie_deviation
    fat_score = abs(total_fat - 20) / max_fat_deviation
    carb_score = abs(total_carbs - 65) / max_carb_deviation
    protein_score = 1 - (total_protein / max_protein)

    # MILP minimizes this score; GA maximizes its negative (fitness).
    objective_score = weight * (
        cost_score + calorie_score + fat_score + carb_score + protein_score
    )
    meal_scores[meal_id] = -objective_score

# STEP 7: Rank meals by fitness, highest first (same as GA)
ranked_meals = sorted(meal_scores.items(), key=lambda meal: meal[1], reverse=True)

# Allow fewer than 8 results for the 3-food mini test; include ties at 8th.
cutoff = ranked_meals[min(8, len(ranked_meals)) - 1][1] if ranked_meals else None

end_time = time.perf_counter()
execution_time = end_time - start_time

# Print the results directly to Terminal (no output file is created)
file = sys.stdout
file.write(" ---------------------------- BRUTE FORCE RESULTS ----------------------------\n\n")
file.write(f"Input: {csv_file.name}\n")
file.write(f"Total unique valid meals found: {len(meal_scores)}\n\n")
file.write("Top 8 Meals Found (including ties)\n\n")

meal_number = 1
for meal_id, fitness in ranked_meals:
    if fitness < cutoff - 1e-12:
        break

    file.write(f"Meal {meal_number}\n\n")

    food_names = []
    for food in meal_items[meal_id]:
        food_names.append(food["food"])
    file.write("Selected Foods: " + ", ".join(food_names) + "\n\n")

    # Original per-category output, using the same saved lists
    for meal in cost_list:
        if meal[0] == meal_id:
            file.write("Cost: $" + format(meal[1], ".2f") + "\n")
            break
    for meal in calories_list:
        if meal[0] == meal_id:
            file.write("Calories: " + format(meal[1], ".0f") + " kcal\n")
            break
    for meal in fat_list:
        if meal[0] == meal_id:
            file.write("Fat: " + format(meal[1], ".1f") + " g\n")
            break
    for meal in protein_list:
        if meal[0] == meal_id:
            file.write("Protein: " + format(meal[1], ".1f") + " g\n")
            break
    for meal in carbs_list:
        if meal[0] == meal_id:
            file.write("Carbs: " + format(meal[1], ".1f") + " g\n")
            break

    file.write(f"Fitness Score: {fitness:.6f}\n")
    file.write(f"Objective Score: {-fitness:.6f}\n\n")
    file.write("****************************************************\n\n")
    meal_number += 1

file.write(f"Execution Time: {execution_time:.6f} seconds\n")

