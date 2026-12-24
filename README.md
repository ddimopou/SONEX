# SONEX

**SONEX – [SDN-cOntrolled NEtwork boX ]**

SONEX is a 5G core network emulation tool developed as part of my Master's thesis at the University of Athens [Dept. of Informatics and Telecommunications]. 
The project focuses on developing a tool in the form of a portable emulated network device 
which is self-managed and self-optimized, and can be connected between any
real network devices, emulating how the 5G core network performs. This plug &
play black-box testbed is also capable of providing KPI metrics of the 5G
network under real circumstances when real network devices are connected to
it.

## Overview

Mininet emulator can be used to create a custom network topology of switches and internal hosts, where hosts can establish communication and
are able to exchange data in a way that emulates end-to-end network topology. This approach is great but not as realistic as it happens to be in real networks.
In a real scenario, the network topology will be somehow complex with possibly hundreds of switches being interconnected and multiple links between them, and hosts
are always real elements, i.e. standalone real servers or virtual machines which may not necessarily be part of the network topology as Mininet currently requires them to be.

Mininet emulator provides the ability to configure the network topology (number of switches and links between them), in a custom way but also requires hosts’
configuration and connection to switches in order to have a functional emulated network.

But what if the hosts are not part of the topology as it always happens to be when we
are talking about real networks and particularly 5G?

SONEX goes beyond the existing mininet capabilities and by leveraging 5G main pillars, SDN & NFV state-of-the-art techniques, provides an
implementation where two real hosts, for example two separate Linux-based VMs, are interconnected and exchange data via this portable testbed.

In this way we succeed in having a real black-box network (a "Network in a box") which can be interleaved anywhere into customer network infrastructure, providing the ability to connect multiple
hosts to our testbed’s external interfaces, administered by different NICs, and establish communication.


This last chapter presents in detail our innovative implemented idea, the so-called
“Network in a box”. Our approach provides the ability to create a custom network
topology, as complex as we decide it to be, based on Mininet VM image which is
connected and managed by POX controller (remote controller running on Mininet VM),
in a portable server configured in a custom way, where we could connect two hosts and
check how they communicate with each other through a network which always adapts
to possible changes such as link failures/delays, QoS type etc., exploiting SDN
capabilities.


The main objectives of SONEX are:
- to develop a 5G network emulation tool
- to make this tool portable, so that it can be interleaved between any client-server setup
- to emulate 5G network conditions, and extract insights on how end-hosts connected to it are affected upon changing 5G network conditions.


## Architecture

The overall architecture of SONEX is illustrated below.

<p align="center">
  <img src="images/Sonex_architecture.png" width="700">
</p>


## Thesis

The project is documented in the following thesis:

**"Contributing to the pathway towards 5G experimentation with an SDN-controlled network box"**

- Author: Dimitris Dimopoulos
- Institution: Dept. of Informatics and Telecommunications [University of Athens]
- Year: 2018
- Thesis: https://pergamos.lib.uoa.gr/item/uoadl:2779436

## Repository Structure

```text
SONEX/
├── OVS_commands.txt   # Detailed description of sequence of command execution 
├── connect.sh         # Setup connection
├── custom_heavy5.py   # Mininet topology
├── disconnect.sh      # Disconnect setup
├── dns.txt            # DNS configuration file
└── README.md
```


## Technologies

- Python
- Oracle VM Virtual
- Mininet
- OVS / OpenFlow
- POX controller

## Acknowledgements

This project was developed as part of my thesis at the Dept. of Informatics: https://di.uoa.gr/en.
