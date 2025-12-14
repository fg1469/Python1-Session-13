
'''Challenge: Implement error handling to ensure that the user enters valid marks (between 0 and 100) for each subject.

=================================================
Input: Ask the user to enter their marks for three subjects.
Processing: Calculate the average of the marks. Determine the grade based on the average:
90 and above: A
80-89: B
70-79: C
60-69: D
Below 60: F
Output: Display the calculated grade.'''

# Ask the user to enter their marks for each subject
mark_input_1 = input("Enter your grade for subject no.1: ")
mark_input_2 = input("Enter your grade for subject no.2: ")
mark_input_3 = input("Enter your grade for subject no.3: ")
mark_total = int(mark_input_1 + mark_input_2 + mark_input_3)
weighted_avg = float(mark_total) / 3

# check the classifications
if 100 >= weighted_avg >= 90 :
    print("A")
elif 80 <= weighted_avg <= 89:
    print("B")
elif 70 <= weighted_avg <= 79:
    print("C")
elif 60 <= weighted_avg <= 69:
    print("D")
elif 0 <= weighted_avg < 60 :
    print("F")
else:
    print("Error: Ensure that the user enters valid marks (between 0 and 100) for each subject.")


