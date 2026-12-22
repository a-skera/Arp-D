from scapy.all import sniff 

"""
    The IP_MAC_Map var will have the MAC:IP mappings
    ex: 'AA:BB:CC:DD:EE':'192.168.1.50'
"""
IP_MAC_Map = {}



def ProcessPacket(packet):
    src_ip = packet['ARP'].psrc
    src_mac = packet['ARP'].hwsrc

    # Check if the MAC address is already in the mapping
    if src_mac not in IP_MAC_Map.keys():
        IP_MAC_Map[src_mac] = src_ip
    else:
        # If the MAC address is already mapped to a different IP, it could be an ARP spoofing attempt
        if IP_MAC_Map[src_mac] != src_ip:
            old_ip = IP_MAC_Map[src_mac]
            message = f"[!] Possible ARP Spoofing Detected: {src_mac} is claiming to be {src_ip}, but was previously mapped to {old_ip}"
            return message


"""
iface here to point to the interface you want to sniff on, cuz I had a different NIC that was assigned
only to the LAN of the Lab.

(You can get the interface name from get_available_interfaces.py)
"""
iface = r"PLACE_YOUR_NIC_NAME"
sniff(iface=iface, count=0, store=0, prn=ProcessPacket, filter="arp")
