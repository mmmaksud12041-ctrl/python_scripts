#Location fiunder by using ip address

ip_loc = {"Camp":"124.78.98.90","Katraj":"198.78.89.89","Sanjay Park":"156.165.87.10","Viman nagar":"225.225.78.89"}    #ip-loc dictionary

ip = input("Enter the IP address for location mapping:")

for loc,ip_addr in ip_loc.items():
    if ip_addr == ip:
        print(f"Location found! \nLocation:{loc}")
        break
    else:
        print("Location not found! Invalid IP address")
