# Systeme d'Organisation Automatique des Fichiers

Organise automatiquement vos fichiers dans une structure de dossiers logique basee sur les types de fichiers et leur anciennete.

## Structure du Projet

```
organiser_fichiers/
    __init__.py          # Package principal
    config.py            # Configuration (categories, seuils)
    organizer.py         # Logique d'organisation
    cli.py               # Interface en ligne de commande
tests/
    test_organizer.py    # Tests unitaires
setup.py                 # Configuration d'installation
organiser_fichiers.py    # Script autonome (legacy)
```

## Structure des Dossiers Crees

```
TRAVAIL/              -> Documents professionnels (PDF, DOCX, PPTX, XLSX)
PERSONNEL/
  Musique/            -> Fichiers audio (MP3, WAV, FLAC)
  Videos/             -> Fichiers video (MP4, AVI, MKV)
  Images/             -> Images (JPG, PNG, GIF)
PROJETS/              -> Code source (PY, JS, HTML, CSS, etc.)
TELECHARGEMENTS/
  Logiciels/          -> Installateurs (EXE, MSI, DMG)
  Archives/           -> Fichiers compresses (ZIP, RAR, 7Z)
ARCHIVES/             -> Fichiers de plus de 6 mois
```

## Installation

```bash
pip install -e .
```

## Utilisation

### Avec le module Python

```bash
python -m organiser_fichiers.cli --dry-run
python -m organiser_fichiers.cli --path /chemin/vers/dossier
```

### Avec le script autonome (legacy)

```bash
python3 organiser_fichiers.py --dry-run
python3 organiser_fichiers.py --path /chemin/vers/dossier
```

### Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Simule l'organisation sans deplacer les fichiers |
| `--path <chemin>` | Repertoire a organiser (defaut : repertoire courant) |
| `--help` | Affiche l'aide |

## Tests

```bash
python -m unittest discover -s tests -v
```

## Regles d'Organisation

### Par Extension

- **TRAVAIL** : `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.doc`, `.xls`, `.ppt`
- **PERSONNEL/Musique** : `.mp3`, `.wav`, `.flac`, `.m4a`, `.aac`, `.ogg`
- **PERSONNEL/Videos** : `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`
- **PERSONNEL/Images** : `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`
- **PROJETS** : `.py`, `.js`, `.html`, `.css`, `.java`, `.cpp`, `.c`, `.ts`, `.jsx`, `.tsx`, `.json`, `.xml`
- **TELECHARGEMENTS/Logiciels** : `.exe`, `.msi`, `.dmg`, `.deb`, `.rpm`
- **TELECHARGEMENTS/Archives** : `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`

### Par Anciennete

Les fichiers de plus de 6 mois (180 jours) sont automatiquement deplaces dans `ARCHIVES/`, quelle que soit leur extension.

### Gestion des Doublons

Si un fichier avec le meme nom existe deja, le script ajoute un suffixe numerique :
`document.pdf` -> `document_1.pdf` -> `document_2.pdf`

## Personnalisation

Modifiez `organiser_fichiers/config.py` pour :
- Ajouter/modifier des categories et extensions
- Changer le seuil d'archivage (`ARCHIVE_AGE_DAYS`)
- Modifier la liste des dossiers ignores

## Licence

Ce script est libre d'utilisation et de modification.
