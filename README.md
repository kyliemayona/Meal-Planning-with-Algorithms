### Meal Planning With Algorithms

### Project Overview
Meal planning is becoming more common, and it is a very helpful task that can save both time and money if done correctly. The goal of this project is to analyze meal planning using three different algorithms. 

An optimal solution for our team would meet the following goals:
- Minimize the total cost
- Get as close as possible to 665 calories
- Get as close to 20 grams of fat
- Get as close to 65 grams of carbohydrates
- Maximize the total protein
- Include at least 3 food items

**Inputs** - Include a CSV file containing available food items, their costs, calories, fat, carbohydrates and protein. The main input file is: meal_planning_main_inputs.csv, located in the main project folder.

**Outputs** - A list of meal combinations ranked according to each algorithm's scoring method. The meal with the best score is considered the optimal solution for that algorithm.



### Team Members
**Ivette Garcia**
Main Responsibilities: Brute Force Approach, Testing, Documentation

**Kylie Maynard** 
Main Responsibilities: MILP Approach, Graphs, Repository Owner

**Micah Burzese**
Main Responsibilities: Genetic Approach, Makefile, Documentation 



### Algorithms
1. **Brute Force** – Systematically explores every possible combination of available food items. It reads the food from the given CSV file and generates combinations containing at least three items. 

For each combination, it calculates the total cost, calories, fat, carbohydrates and protein. It then ranks each meal in the 5 categories and adds the ranking points together. The meal with the lowest total number of points receives the best ranking.

Checks every valid combination, so it can find the best meal according to its ranking system.


2. **Genetic Algorithm** – Represents each possible meal as a chromosome. Each food item is represented by a binary value. 
- 1 means the food item is included
- 0 means the food item is not included

The algorithm starts with a population of randomly generated meals. It evaluates each meal using a fitness score based on the five optimization goals. It then selects meals, uses crossover to combine parts of two meals, and uses mutation to randomly change some food selections. This process repeats over multiple generations to find better meal combinations. The meals with the best fitness scores are kept as the top results. 

Uses a randomized process, so it may not find every possible combination or the absolute best solution.


3. **MILP** – Mixed-Integer Linear Programming is the third algorithm we chose. This algorithms uses mathematical optimization to find the best meal combinations. 
Each food item is represented by a binary decision variable:
- 1 means the food item is included
- 0 means the food item is not included

The model includes a constraint requiring each meal to contain at least three food items. It calculates the total cost, calories, fat, carbohydrates and protein for each meal. The algorithm uses an objective function that combines the five optimization goals into one score. It minimizes this score to find the best meal combinations. After finding a meal, the model adds a constraint to prevent that same combination from being selectd again.
   
Uses an optimization solver to find the best solutions according to its objective function. It can also find multiple distinct meals by adding constraints after each solution.


### Building and Running
**Dependencies** - Our Project uses Python and the following libraries: PuLP(for the MILP algorithm)
CBC Solver (used by the MILP algorithm)

**Running the Algorithms** - Below are the following commands from the main project folder: 

Brute Force: python src/brute_force/mealPlanning_BF_main.py
Genetic: python src/genetic/mealPlanning_GA_main.py
MILP: python src/milp/MealPlanning_MILP_main.py


### Example Input and Output

**Input:** test_3_foods.csv
**Brute Force Output:** 
 ---------------------------- BRUTE FORCE RESULTS ---------------------------- 

Total unique valid meals found: 1

Top 8 Meals Found

Meal 1

Selected Foods: White rice (cooked), Chicken breast (cooked), Eggs

Cost: $2.60
Calories: 494 kcal
Fat: 13.3 g
Protein: 43.6 g
Carbs: 44.8 g
Total Points: 5


Execution Time: 0.000000 seconds
 --------------------------------------------------------------------------------

**MILP Output**
No more optimal meals found.
Solver status: Infeasible

Top Meal Combinations
 ------------------------------

Meal 1 - Best Meal
White rice (cooked)
Chicken breast (cooked)
Eggs
Number of food items: 3
Cost: $ 2.6
Calories: 494.0
Fat: 13.3 grams
Carbohydrates: 44.8 grams
Protein: 43.6 grams
Calorie deviation: 171.0
Fat deviation: 6.7 grams
Carbohydrate deviation: 20.2 grams
Score: 0.380582
 ------------------------------

Number of meals found: 1
Execution time: 4.315334 seconds

The MILP algorithm found the only valid meal combination. After adding a constraint to prevent the same combination from being selected again, the solver could not find another valid meal.

### Experimental Results
The three algorithms are evaluated using the same meal-planning problem and nutritional targets.

The results will be compared using:
- Number of valid meals found
- Best meal combination
- Total cost
- Calories, fat, carbohydrates and protein
- Algorithm execution time

All results will be saved in the repository.
**Our Tests Include:**
- Testing with all 15 food items
- Testing with only 3 food items
- Testing with 5 food items

There is a total of 9 results files covering Three different algorithms and three different tests.

[Main Results](https://github.com/kyliemayona/Meal-Planning-with-Algorithms/tree/main/Results/mainResults)


[Test3ItemsResults](https://github.com/kyliemayona/Meal-Planning-with-Algorithms/tree/main/Results/test3ItemsResults)


[Test5ItemsResults](https://github.com/kyliemayona/Meal-Planning-with-Algorithms/tree/main/Results/test5ItemsResults)



### Generative AI Statement
ChatGPT(OpenAI) was used as a helpful tool. Its main uses were debugging, testing and understanding code. It helped with explaining errors, improve our brainstorming process and answer questions about the algorithms.

All code was reviewed and tested by our team. With assistance, our team was able to review and refresh our Python knowledge, as well as learn how to implement Genetic and MILP algorithms which were both very new to us. 

Even with the help of generative AI, we can confidently say that we understand how the 3 algorithms work, and that we have learned a lot throughout the project.
