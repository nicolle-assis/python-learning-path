first_octet = int(input("First octet: "))
second_octet = int(input("Second octet: "))
third_octet = int(input("Third octet: "))
fourth_octet = int(input("Fourth octet: "))
prefix_size = int(input("Prefix size: "))

number_first = first_octet * 256 ** 3
number_second = second_octet * 256 ** 2
number_third = third_octet * 256
address_number = number_first + number_second + number_third + fourth_octet

total_addresses = 2 ** (32 - prefix_size)
usable_hosts = total_addresses - 2

print("=" * 30)

print("Address:", end=" ")
print(first_octet, second_octet, third_octet, fourth_octet, sep=".", end="/")
print(prefix_size)

print("As a number:", address_number)
print("Total addresses:", total_addresses)
print("Usable hosts:", usable_hosts)
