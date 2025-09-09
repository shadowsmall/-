import subprocess

# Liste des méta-paquets principaux de Kali à désinstaller
meta_packages = [
    "kali-linux-default",
    "kali-linux-top10",
    "kali-linux-all",
    "kali-linux-large",
    "kali-linux-wireless",
    "kali-linux-forensic",
    "kali-linux-web",
    "kali-linux-pwtools",
    "kali-linux-full"
]

for pkg in meta_packages:
    print(f"Désinstallation de {pkg} ...")
    subprocess.run(["sudo", "apt", "remove", "-y", pkg])

# Nettoyage des dépendances inutiles
print("Nettoyage des dépendances ...")
subprocess.run(["sudo", "apt", "autoremove", "-y"])

print("Désinstallation complète terminée !")