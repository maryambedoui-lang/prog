from netmiko import ConnectHandler

# Informations du routeur
router = {
    "device_type": "cisco_ios",
    "host": "sandbox-iosxe-latest-1.cisco.com",
    "username": "admin",
    "password": "CisC012345",
    "port": 22,
}

# Connexion au routeur
connection = ConnectHandler(**router)

# 1️⃣ Afficher la date du routeur
print("=== Date du routeur ===")
clock = connection.send_command("show clock")
print(clock)

# 2️⃣ Afficher les interfaces et les enregistrer dans un fichier
interfaces = connection.send_command("show ip interface brief")

with open("interfaces.txt", "w") as file:
    file.write(interfaces)

print("Interfaces sauvegardées dans interfaces.txt")

# 3️⃣ Configurer une interface loopback
config_commands = [
    "interface loopback0",
    "ip address 10.8.8.8 255.255.255.240",
    "no shutdown"
]

connection.send_config_set(config_commands)

print("Interface Loopback0 configurée")

# Fermer la connexion
connection.disconnect()
