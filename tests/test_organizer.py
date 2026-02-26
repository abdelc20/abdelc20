"""Tests unitaires pour l'organisateur de fichiers."""

import os
import tempfile
import unittest
from pathlib import Path

from organiser_fichiers.config import CATEGORIES, ARCHIVE_AGE_DAYS
from organiser_fichiers.organizer import get_destination_folder, organize_files


class TestGetDestinationFolder(unittest.TestCase):
    """Tests pour la fonction get_destination_folder."""

    def test_pdf_goes_to_travail(self):
        self.assertEqual(get_destination_folder("rapport.pdf", 0), "TRAVAIL")

    def test_docx_goes_to_travail(self):
        self.assertEqual(get_destination_folder("doc.docx", 0), "TRAVAIL")

    def test_mp3_goes_to_musique(self):
        self.assertEqual(get_destination_folder("chanson.mp3", 0), "PERSONNEL/Musique")

    def test_mp4_goes_to_videos(self):
        self.assertEqual(get_destination_folder("film.mp4", 0), "PERSONNEL/Videos")

    def test_jpg_goes_to_images(self):
        self.assertEqual(get_destination_folder("photo.jpg", 0), "PERSONNEL/Images")

    def test_py_goes_to_projets(self):
        self.assertEqual(get_destination_folder("script.py", 0), "PROJETS")

    def test_zip_goes_to_archives_telechargements(self):
        self.assertEqual(get_destination_folder("archive.zip", 0), "TELECHARGEMENTS/Archives")

    def test_exe_goes_to_logiciels(self):
        self.assertEqual(get_destination_folder("installer.exe", 0), "TELECHARGEMENTS/Logiciels")

    def test_unknown_extension_returns_none(self):
        self.assertIsNone(get_destination_folder("fichier.xyz", 0))

    def test_old_file_goes_to_archives(self):
        self.assertEqual(get_destination_folder("rapport.pdf", ARCHIVE_AGE_DAYS), "ARCHIVES")

    def test_recent_file_not_archived(self):
        self.assertNotEqual(get_destination_folder("rapport.pdf", ARCHIVE_AGE_DAYS - 1), "ARCHIVES")

    def test_case_insensitive_extension(self):
        self.assertEqual(get_destination_folder("image.JPG", 0), "PERSONNEL/Images")


class TestOrganizeFiles(unittest.TestCase):
    """Tests pour la fonction organize_files en mode dry_run."""

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.pdf"
            test_file.touch()

            organize_files(base_dir=tmpdir, dry_run=True)

            self.assertTrue(test_file.exists())

    def test_organize_moves_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.pdf"
            test_file.write_text("contenu")

            organize_files(base_dir=tmpdir, dry_run=False)

            self.assertFalse(test_file.exists())
            moved_file = Path(tmpdir) / "TRAVAIL" / "test.pdf"
            self.assertTrue(moved_file.exists())

    def test_ignores_unknown_extensions(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "fichier.xyz"
            test_file.touch()

            moved, skipped = organize_files(base_dir=tmpdir, dry_run=True)

            self.assertEqual(moved, 0)
            self.assertEqual(skipped, 1)


if __name__ == '__main__':
    unittest.main()
