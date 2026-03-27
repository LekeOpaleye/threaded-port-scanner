# Threaded Port Scanner

A Python-based port scanner that utilises multithreading to efficiently scan a range of ports for a target IP address.


### Project Motivation

This project was built to develop understanding of networking concepts and programming with sockets, with an emphasis
on how multithreading can greatly improve performance for I/O bound operations.


### Features

- Scans a range of ports for a specified, user inputted IP address
- Uses multithreading to improve efficiency of port checking
- Identifies the common services running on open ports
- Adjustable connection timeouts to ensure efficiency with differing range sizes
- Validation for IP addresses and ports


### Functionality

Each port is scanned using a separate thread. Network operations are I/O bound, so multithreading can greatly improve performance
due to the ability to check multiple ports simultaneously, which wouldn't be possible with sequential scans. 

A thread lock is also utilised to avoid race conditions as each thread also updates a list of open ports and their services.


### Setup

1. Clone github repo:
   git clone https://github.com/LekeOpaleye/threaded-port-scanner.git

2. Navigate to folder:
   cd threaded-port-scanner

3. Run script:
   python port_scanner.py


### Usage

Enter the target IP and port range when prompted:

Enter Target IP: 192.168.1.1  
Enter first port: 20  
Enter second port: 100  

Example output:
Output is returned as a list of tuples: [(port, service)]

[(22, 'SSH'), (88, 'Unknown')]


### Future Improvements

- Sort output for better readability
- Save results to a file
- Implement thread pooling to limit resource usage
- Add support for UDP scanning