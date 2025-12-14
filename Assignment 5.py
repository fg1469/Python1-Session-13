'''
Challenge: Implement error handling to ensure that the user enters a non-negative number for the time duration.

=======================================================
Input: Prompt the user to enter a time duration in hours.
Processing: Convert the time duration to minutes and seconds.
Output: Display the converted time duration in minutes and seconds.
'''


time_hours = float(input("Enter a time duration in hours: "))
time_minutes = float(time_hours)*60
time_seconds = float(time_minutes)*60


# This is the output below

print("Time in minutes is:", time_minutes, "minutes.")
print("Time in seconds is:", time_seconds, "seconds.")