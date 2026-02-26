"""
Configuration des catégories de fichiers et des seuils d'archivage.
"""

# Dossiers de destination selon les extensions
CATEGORIES = {
    'TRAVAIL': ['.pdf', '.docx', '.pptx', '.xlsx', '.doc', '.xls', '.ppt'],
    'PERSONNEL/Musique': ['.mp3', '.wav', '.flac', '.m4a', '.aac', '.ogg'],
    'PERSONNEL/Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
    'PERSONNEL/Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'PROJETS': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.ts', '.jsx', '.tsx', '.json', '.xml'],
    'TELECHARGEMENTS/Logiciels': ['.exe', '.msi', '.dmg', '.deb', '.rpm'],
    'TELECHARGEMENTS/Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
}

# Seuil d'ancienneté pour les archives (6 mois)
ARCHIVE_AGE_DAYS = 180

# Dossiers à ignorer lors du parcours
IGNORE_DIRS = {'TRAVAIL', 'PERSONNEL', 'PROJETS', 'TELECHARGEMENTS', 'ARCHIVES', '.git', '__pycache__'}

# Fichiers à ignorer
IGNORE_FILES = {'organiser_fichiers.py'}
