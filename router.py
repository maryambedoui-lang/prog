from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "sandbox-iosxe-latest-1.cisco.com",
    "username": "admin",
    "password": "CisC012345",
    "port": 22,
}

def main():
    connexion = ConnectHandler(**device)

    # 1) Show clock
    print("- DATE DU ROUTEUR -")
    print(connexion.send_command("show clock"))

    # 2) Sauvegarde des interfaces
    print("\n- SAUVEGARDE DES INTERFACES -")
    interfaces = connexion.send_command("show ip interface brief")
    with open("interfaces.txt", "w") as f:
        f.write(interfaces)
    print("Interfaces enregistrées dans interfaces.txt")

    # 3) Configuration loopback
    print("\n- CONFIGURATION LOOPBACK -")
    config_commands = [
        "interface loopback10",
        "ip address 10.10.10.10 255.255.255.240",
        "no shutdown"
    ]

    connexion.send_config_set(config_commands)
    print("Loopback configurée avec succès.")

    connexion.disconnect()

if __name__ == "__main__":
    main()
