#!/bin/bash
# connect.sh
# this will attach Mininet switch s6 to the Internet
sudo ovs-vsctl add-port s6 enp0s3
sudo ifconfig enp0s3 0
sudo ifconfig s6 192.168.1.72
sudo ip route add 192.168.1.0/24 dev s6 proto kernel scope link src 192.168.1.72
sudo ip route add default via 192.168.1.254 dev s6
sudo ip route show
ping -c 3 google.com
