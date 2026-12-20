first_ping = int(input("1. Ping: "))
second_ping = int(input("2. Ping: "))
third_ping = int(input("3. Ping: "))
fourth_ping = int(input("4. Ping: "))

average = (first_ping + second_ping + third_ping + fourth_ping) / 4
min_ping = min(first_ping, second_ping, third_ping, fourth_ping)
max_ping = max(first_ping, second_ping, third_ping, fourth_ping)
jitter = max_ping - min_ping

print("Average:", round(average, 2), "ms")
print("Min:", min_ping, "ms")
print("Max:", max_ping, "ms")
print("Jitter:", jitter, "ms")