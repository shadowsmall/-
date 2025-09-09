#!/bin/bash

# Liste des méta-paquets à désinstaller
meta_packages=(
  kali-linux-default
  kali-linux-top10
  kali-linux-all
  kali-linux-large
  kali-linux-wireless
  kali-linux-forensic
  kali-linux-web
  kali-linux-pwtools
  kali-linux-full
)

for pkg in "${meta_packages[@]}"; do
  echo "Désinstallation de $pkg ..."
  sudo apt remove -y "$pkg"
done

echo "Nettoyage des dépendances ..."
sudo apt autoremove -y

echo "Désinstallation complète terminée !"