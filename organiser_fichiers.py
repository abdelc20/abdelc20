#!/usr/bin/env python3
"""
Script d'organisation automatique des fichiers
Organise les fichiers selon leurs extensions et leur ancienneté
"""

import os
import shutil
from datetime import datetime, timedelta
from pathlib import Path

# Configuration des dossiers de destination selon les extensions
CATEGORIES = {
    'TRAVAIL': ['.pdf', '.docx', '.pptx', '.xlsx', '.doc', '.xls', '.ppt'],
    'PERSONNEL/Musique': ['.mp3', '.wav', '.flac', '.m4a', '.aac', '.ogg'],
    'PERSONNEL/Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
    'PERSONNEL/Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'PROJETS': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.ts', '.jsx', '.tsx', '.json', '.xml'],
    'TÉLÉCHARGEMENTS/Logiciels': ['.exe', '.msi', '.dmg', '.deb', '.rpm'],
    'TÉLÉCHARGEMENTS/Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
}

# Seuil d'ancienneté pour les archives (6 mois)
ARCHIVE_AGE_DAYS = 180

def get_file_age_days(file_path):
    """Calcule l'âge d'un fichier en jours"""
    try:
        file_time = os.path.getmtime(file_path)
        file_date = datetime.fromtimestamp(file_time)
        age = datetime.now() - file_date
        return age.days
    except Exception as e:
        print(f"Erreur lors du calcul de l'âge de {file_path}: {e}")
        return 0

def get_destination_folder(file_path, file_age_days):
    """Détermine le dossier de destination pour un fichier"""
    file_ext = Path(file_path).suffix.lower()

    # Si le fichier a plus de 6 mois, il va dans ARCHIVES
    if file_age_days >= ARCHIVE_AGE_DAYS:
        return 'ARCHIVES'

    # Sinon, on cherche la catégorie selon l'extension
    for category, extensions in CATEGORIES.items():
        if file_ext in extensions:
            return category

    return None  # Fichier non catégorisé

def organize_files(base_dir='.', dry_run=False):
    """
    Organise les fichiers du répertoire de base

    Args:
        base_dir: Répertoire de base à organiser
        dry_run: Si True, simule l'organisation sans déplacer les fichiers
    """
    base_path = Path(base_dir)
    files_moved = 0
    files_skipped = 0

    # Liste des dossiers à ignorer
    ignore_dirs = {'TRAVAIL', 'PERSONNEL', 'PROJETS', 'TÉLÉCHARGEMENTS', 'ARCHIVES', '.git', '__pycache__'}

    print("=" * 60)
    print("ORGANISATION DES FICHIERS")
    print("=" * 60)
    if dry_run:
        print("MODE SIMULATION - Aucun fichier ne sera déplacé")
    print()

    # Parcourir tous les fichiers du répertoire
    for item in base_path.iterdir():
        # Ignorer les dossiers et les fichiers cachés
        if item.is_dir():
            if item.name not in ignore_dirs:
                print(f"⚠️  Dossier ignoré: {item.name}")
            continue

        if item.name.startswith('.') or item.name == 'organiser_fichiers.py':
            continue

        # Calculer l'âge du fichier
        age_days = get_file_age_days(item)

        # Déterminer la destination
        destination = get_destination_folder(item.name, age_days)

        if destination is None:
            print(f"⊘ Ignoré (extension non reconnue): {item.name}")
            files_skipped += 1
            continue

        # Chemin de destination complet
        dest_path = base_path / destination / item.name

        # Afficher l'information
        age_info = f" (âge: {age_days} jours)" if age_days >= ARCHIVE_AGE_DAYS else ""
        print(f"→ {item.name}{age_info}")
        print(f"  Destination: {destination}/")

        if not dry_run:
            try:
                # Créer le dossier de destination si nécessaire
                dest_path.parent.mkdir(parents=True, exist_ok=True)

                # Gérer les fichiers en double
                if dest_path.exists():
                    base_name = dest_path.stem
                    extension = dest_path.suffix
                    counter = 1
                    while dest_path.exists():
                        new_name = f"{base_name}_{counter}{extension}"
                        dest_path = dest_path.parent / new_name
                        counter += 1
                    print(f"  ⚠️  Renommé en: {dest_path.name}")

                # Déplacer le fichier
                shutil.move(str(item), str(dest_path))
                files_moved += 1
                print(f"  ✓ Déplacé avec succès")
            except Exception as e:
                print(f"  ✗ Erreur lors du déplacement: {e}")
                files_skipped += 1
        else:
            files_moved += 1

        print()

    # Résumé
    print("=" * 60)
    print("RÉSUMÉ")
    print("=" * 60)
    if dry_run:
        print(f"Fichiers qui seraient déplacés: {files_moved}")
    else:
        print(f"Fichiers déplacés: {files_moved}")
    print(f"Fichiers ignorés: {files_skipped}")
    print()

def main():
    """Point d'entrée principal"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Organise automatiquement les fichiers selon leurs extensions et leur ancienneté"
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help="Simule l'organisation sans déplacer les fichiers"
    )
    parser.add_argument(
        '--path',
        default='.',
        help="Chemin du répertoire à organiser (défaut: répertoire courant)"
    )

    args = parser.parse_args()

    organize_files(base_dir=args.path, dry_run=args.dry_run)

if __name__ == '__main__':
    main()
