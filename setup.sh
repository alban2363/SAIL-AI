#!/bin/bash
set -e

echo "=== Mise à jour des paquets ==="
sudo apt update && sudo apt upgrade -y

echo "=== Installation de pciutils (pour lspci) ==="
sudo apt install -y pciutils

echo "=== Installation de Python3, pip et venv ==="
sudo apt install -y python3 python3-pip python3-venv

echo "=== Création et activation de l'environnement virtuel ==="
python3 -m venv venv
source venv/bin/activate

echo "=== Mise à jour de pip ==="
pip install --upgrade pip

echo "=== Installation des dépendances Python ==="
pip install -r requirements.txt

echo "=== INSTALLATION DE TORCH ==="
# COLLEZ ICI LA LIGNE D'INSTALLATION DE TORCH ADAPTÉE À VOTRE MATÉRIEL en dessous 
#-------------------------------------------------------------------------------

pip install torch --index-url https://download.pytorch.org/whl/cpu

#-------------------------------------------------------------------------------

echo " /!\ Installation terminée !"