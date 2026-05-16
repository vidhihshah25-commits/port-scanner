# Port Scanner

A lightweight TCP connect port scanner — a small project that demonstrates more than a long skill list ever could.

## Features

- TCP connect scan with service identification
- Multi-threaded for performance
- Custom port ranges and timeout control
- Output in plain text or JSON

## Usage

```bash
python port_scanner.py 192.168.1.1 -p 1-1024
python port_scanner.py 10.0.0.1 -p 22,80,443 --timeout 2
python port_scanner.py scanme.nmap.org -p 1-1000 --json results.json
```

## Example Output

```
PORT     STATE  SERVICE
22/tcp   open   SSH
80/tcp   open   HTTP
443/tcp  open   HTTPS
3306/tcp closed MySQL
```

## Why a small project?

A single working tool is worth more than a wall of bullet points. This scanner is simple, focused, and immediately useful.
