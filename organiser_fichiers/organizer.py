"""
Logique principale d'organisation des fichiers.
"""

import os
import shutil
from datetime import datetime
from pathlib import Path

from .config import CATEGORIES, ARCHIVE_AGE_DAYS, IGNORE_DIRS, IGNORE_FILES


def get_file_age_days(file_path):
    """Calcule l'âge d'un fichier en jours."""
    try:
        file_time = os.path.getmtime(file_path)
        file_date = datetime.fromtimestamp(file_time)
        age = datetime.now() - file_date
        return age.days
    except Exception as e:
        print(f"Erreur lors du calcul de l'age de {file_path}: {e}")
        return 0


def get_destination_folder(file_name, file_age_days):
    """Determine le dossier de destination pour un fichier."""
    file_ext = Path(file_name).suffix.lower()

    if file_age_days >= ARCHIVE_AGE_DAYS:
        return 'ARCHIVES'

    for category, extensions in CATEGORIES.items():
        if file_ext in extensions:
            return category

    return None


def _resolve_duplicate(dest_path):
    """Gere les fichiers en double en ajoutant un suffixe numerique."""
    if not dest_path.exists():
        return dest_path

    base_name = dest_path.stem
    extension = dest_path.suffix
    counter = 1
    while dest_path.exists():
        new_name = f"{base_name}_{counter}{extension}"
        dest_path = dest_path.parent / new_name
        counter += 1

    print(f"  Renomme en: {dest_path.name}")
    return dest_path


def organize_files(base_dir='.', dry_run=False):
    """
    Organise les fichiers du repertoire de base.

    Args:
        base_dir: Repertoire de base a organiser.
        dry_run: Si True, simule l'organisation sans deplacer les fichiers.

    Returns:
        Tuple (fichiers deplaces, fichiers ignores).
    """
    base_path = Path(base_dir)
    files_moved = 0
    files_skipped = 0

    print("=" * 60)
    print("ORGANISATION DES FICHIERS")
    print("=" * 60)
    if dry_run:
        print("MODE SIMULATION - Aucun fichier ne sera deplace")
    print()

    for item in base_path.iterdir():
        if item.is_dir():
            if item.name not in IGNORE_DIRS:
                print(f"  Dossier ignore: {item.name}")
            continue

        if item.name.startswith('.') or item.name in IGNORE_FILES:
            continue

        age_days = get_file_age_days(item)
        destination = get_destination_folder(item.name, age_days)

        if destination is None:
            print(f"  Ignore (extension non reconnue): {item.name}")
            files_skipped += 1
            continue

        dest_path = base_path / destination / item.name

        age_info = f" (age: {age_days} jours)" if age_days >= ARCHIVE_AGE_DAYS else ""
        print(f"-> {item.name}{age_info}")
        print(f"   Destination: {destination}/")

        if not dry_run:
            try:
                dest_path.parent.mkdir(parents=True, exist_ok=True)
                dest_path = _resolve_duplicate(dest_path)
                shutil.move(str(item), str(dest_path))
                files_moved += 1
                print(f"   Deplace avec succes")
            except Exception as e:
                print(f"   Erreur lors du deplacement: {e}")
                files_skipped += 1
        else:
            files_moved += 1

        print()

    print("=" * 60)
    print("RESUME")
    print("=" * 60)
    if dry_run:
        print(f"Fichiers qui seraient deplaces: {files_moved}")
    else:
        print(f"Fichiers deplaces: {files_moved}")
    print(f"Fichiers ignores: {files_skipped}")
    print()

    return files_moved, files_skipped
