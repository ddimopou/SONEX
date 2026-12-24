#!/bin/bash
# connect.sh
# this will detach Mininet switch s6 to the Internet
sudo ovs-vsctl del-port s6 enp0s3
sudo ifconfig s6 0
sudo ip route del 192.168.1.0/24 dev s6 proto kernel scope link src 192.168.1.72
sudo ip route del default via 192.168.1.254 dev s6
sudo ifconfig enp0s3 192.168.1.72
sudo ip route show
ping -c 3 google.com
