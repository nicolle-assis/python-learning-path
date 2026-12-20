start_hour = int(input("Start time: "))
start_minutes = int(input("At what minute did it start? "))
duration_minutes = int(input("How many minutes did it last? "))

total_minutes = start_minutes + duration_minutes
final_minutes = total_minutes % 60
extra_hours = total_minutes // 60
total_hours = start_hour + extra_hours
final_hours = total_hours % 24

print(final_hours, final_minutes, sep=":")
