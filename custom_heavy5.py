# Topology

from mininet.topo import Topo
import time, re, sys, subprocess, os
from mininet.cli import CLI
from mininet.net import Mininet
from mininet.link import TCLink

class MyTopo( Topo ):
    "Simple topology example."
    def __init__( self ):
        "Create custom topo."
        # Initialize topology
        Topo.__init__( self )
        # Add hosts and switches
        host1 = self.addHost('h1', mac = '00:00:00:00:00:01')
        host2 = self.addHost('h2', mac = '00:00:00:00:00:02')
        switch1 = self.addSwitch('s1')
        switch2 = self.addSwitch('s2')
        switch3 = self.addSwitch('s3')
        switch4 = self.addSwitch('s4')
        switch5 = self.addSwitch('s5')
        switch6 = self.addSwitch('s6')
        # Add links
        self.addLink(switch1, switch2)
        self.addLink(switch2, switch3)
        self.addLink(switch3, switch4)
        self.addLink(switch1, switch5)
        self.addLink(switch5, switch4)
        self.addLink(switch1, switch6)
        self.addLink(switch4, switch6)
        self.addLink(host1, switch1)
        self.addLink(host2, switch4)
topos = { 'mytopo': MyTopo }