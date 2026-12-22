## How It Works

ARP Sentinel consists of two main components:

### 1. Interface Detector

Identifies the available network interfaces and their associated IP addresses, helping the user identify the interface connected to the target network.

The selected interface name is then used by the ARP monitoring component.

### 2. ARP Detector

Uses Scapy to capture ARP packets on the selected network interface.

For every captured ARP packet, the detector extracts:

- **Sender MAC Address:** The hardware address advertised in the ARP packet.
- **Sender IP Address:** The IP address advertised in the ARP packet.

The tool maintains a dictionary using the following structure:

```python
IP_MAC_Map = {
    "AA:BB:CC:DD:EE:FF": "192.168.10.1"
}
```

When a previously observed MAC address advertises a different IP address, the detector generates a potential ARP spoofing alert.

### Detection Logic

For example:

**Previously observed association:**

```text
MAC: AA:BB:CC:DD:EE:FF
IP: 192.168.10.1
```

**Newly observed association:**

```text
MAC: AA:BB:CC:DD:EE:FF
IP: 192.168.10.50
```

The detector identifies the changed association and reports a potential ARP spoofing attempt.

**Note:** This detection approach focuses on MAC-to-IP association changes. It does not currently detect every form of ARP poisoning, particularly cases where a different MAC address claims an already-known IP address.
