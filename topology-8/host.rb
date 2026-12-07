class Machine
    def initialize(nic, ports,ip,mac, interfaces)
        @nic = nic
        # port service web (80, 8080)
        # port service web securisé (443, 8443)
        @ports = ports
        # localhost (boucle locale)
        @interfaces = interfaces
        # l'adresse si dessous est code sur 32 bits / 4 octets (bytes)
        # ex d'adresse ip interne 192.168.10.10 ( non routable sur Internet )
        # ex d'adresse ip routable sur Internet ( 200.10.100.10)
        @ip = ip
        # 1 -> F (F base 16) ( 16 base 10)
        # 48 bits / 6 octets
        # 8 bits -> 1 octet
        @mac = mac
    end
    def add_to_subnet(subnet)
        #192.168.20.0/24
        # indisponible : 192.168.20.0 (adresse du reseau )
        # indisponible : 192.168.20.255 ( adresse de diffusion)

        @subnet = subnet
    end
    def use_transport_protocol (protocol = "tcp")
        @protocol = protocol
        # osi : 7 - application (dhcp) ; 6-presentation (tls,ssl) ; 5-session ; 4-transport ; 3-reseau ; 2-lisaison ; 1-physique
    end

end


