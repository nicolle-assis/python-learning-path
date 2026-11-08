hostname = "Server1" # text name
ip_address = "192.168.0.1" # text: it has dots and we do not calculate with it 
vlan_id = 32 # integer: we compare and count with it 
is_up = True # boolean: only True or False

print("Host name:", hostname, type(hostname))
print("IP address:", ip_address, type(ip_address))
print("VLAN ID:", vlan_id, type(vlan_id))
print("Is up:", is_up, type(is_up))