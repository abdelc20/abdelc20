#!/usr/bin/env python3
"""
Interface en ligne de commande pour l'organisateur de fichiers.
"""

import argparse

from .organizer import organize_files


def main():
    """Point d'entree principal."""
    parser = argparse.ArgumentParser(
        description="Organise automatiquement les fichiers selon leurs extensions et leur anciennete"
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help="Simule l'organisation sans deplacer les fichiers"
    )
    parser.add_argument(
        '--path',
        default='.',
        help="Chemin du repertoire a organiser (defaut: repertoire courant)"
    )

    args = parser.parse_args()
    organize_files(base_dir=args.path, dry_run=args.dry_run)


if __name__ == '__main__':
    main()
