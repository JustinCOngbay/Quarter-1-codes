import numpy as np

steps = np.array([
    [4500, 5200, 4800, 5000, 5300],
    [4000, 4100, 3900, 4200, 4600],
    [6000, 5800, 5900, 6100, 6200]
])
names = ["Ben", "Jamie", "Yahu"]

print("Step Count Summary:\n")
for i in range(len(steps)):
    total = steps[i].sum()
    average = steps[i].mean()
    print(names[i], "steps:", steps[i])
    print("Total steps:", total)
    print("Average steps:", round(average, 2))
    print()

max_steps = steps.max()
print("Highest step count recorded:", max_steps)

#PSUEDOCODE:
#START PROGRAM

#IMPORT numpy library

#CREATE 2D array 'steps' with step data for 3 people across 5 days:
    #Row 1: Ben's steps [4500, 5200, 4800, 5000, 5300]
    #Row 2: Jamie's steps [4000, 4100, 3900, 4200, 4600]
    #Row 3: Yahu's steps [6000, 5800, 5900, 6100, 6200]

#CREATE list 'names' with names: ["Ben", "Jamie", "Yahu"]

#PRINT header "Step Count Summary:"

#FOR each person index i FROM 0 TO length of steps:
    #CALCULATE total = sum of all steps in row i
    #CALCULATE average = mean of all steps in row i
    
    #PRINT steps array for person i
    #PRINT total steps for person i
    #PRINT average steps rounded to 2 decimal places
    #PRINT blank line for formatting

#END FOR

#CALCULATE max_steps = maximum value in entire 2D array

#PRINT highest step count recorded from entire dataset

#END PROGRAM

#Short explanation:
#1. Arrays help analyze data more easily because they organize everything neatly in one place, so instead of having numbers scattered everywhere, you can see all the information at a glance. When all the data is organized in an array, you can easily spot patterns, find the highest or lowest value, or compare different people's information side by side. With arrays, you can also do math on lots of numbers at once, which lets you calculate totals, averages, and find maximums for all your data with just a few lines of code instead of doing it manually for each number.
#2. Easiest Part: Using built-in functions like sum() and mean() to quickly calculate totals and averages for each person's steps. This is easy because you don't have to write out the math yourself, and it works perfectly with arrays.
#   Hardest Part: Figuring out how to find the maximum step count across the entire dataset and which person achieved it.
