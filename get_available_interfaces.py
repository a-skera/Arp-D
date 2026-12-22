from scapy.all import get_if_list, get_if_addr

#get_if_list: get_interface_list
#get_if_addr: get_interface_address

for iface in get_if_list():
    try:
        print(f"Interface: {iface}")
        print(f"IP: {get_if_addr(iface)}")
        print("-" * 40)
    except Exception as e:
        print(f"error {e}")

    
