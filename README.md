# 📡 Network Packet Analyzer  

A lightweight Python tool for capturing and analyzing network packets.  
Inspired by Wireshark, but simplified for learning networking & security concepts.  

---

## ✨ Features
- 📡 Capture live packets  
- 🔍 Display packet details (source, destination, protocol, length)  
- 📊 Summarize traffic statistics  
- 🧩 Extensible for custom protocol parsing  

---

## 🛠️ Tech Used
- Python 3  
- `scapy` library for packet capture  

---

## 🚀 Usage
```bash
git clone https://github.com/koirala98/network-packet-analyzer.git
cd network-packet-analyzer
pip install -r requirements.txt
sudo python analyzer.py
```

---

## 📸 Example Output
```
[+] Capturing packets...
Source: 192.168.1.5 -> Dest: 172.217.5.110 | Protocol: TCP | Length: 60
Source: 192.168.1.5 -> Dest: 8.8.8.8        | Protocol: UDP | Length: 76
```

---

## 📚 Learning Outcome
- Networking fundamentals  
- Packet sniffing basics  
- Python scripting for cybersecurity  
