
import os
import tempfile
import time
from io import BytesIO
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from . import views


User = get_user_model()


class CSVAnalyzerTestBase(TestCase):
    """Shared setup using an isolated temporary upload directory."""

    def setUp(self):
        super().setUp()

        self.temp_dir = tempfile.TemporaryDirectory()
        self.upload_root = Path(self.temp_dir.name) / "csv_uploads"

        self.upload_root_patcher = patch.object(
            views,
            "UPLOAD_ROOT",
            self.upload_root,
        )
        self.upload_root_patcher.start()

        self.user = User.objects.create_user(
            username="csv_test_user",
            password="TestPassword123!",
        )

        self.client.login(
            username="csv_test_user",
            password="TestPassword123!",
        )

    def tearDown(self):
        self.upload_root_patcher.stop()
        self.temp_dir.cleanup()
        super().tearDown()

    def make_csv(self, content, filename="test.csv"):
        return SimpleUploadedFile(
            filename,
            content.encode("utf-8"),
            content_type="text/csv",
        )

    def upload_valid_csv(self):
        response = self.client.post(
            reverse("csv_analyzer:upload"),
            {
                "csv_file": self.make_csv(
                    "Name,Score\nAarav,80\nDiya,90\n"
                )
            },
        )
        return response


class CSVParsingTests(TestCase):

    def test_reads_standard_csv(self):
        dataframe, encoding = views._read_csv(
            b"Name,Score\nAarav,80\nDiya,90\n"
        )

        self.assertEqual(len(dataframe), 2)
        self.assertEqual(list(dataframe.columns), ["Name", "Score"])

    def test_reads_semicolon_delimited_csv(self):
        dataframe, encoding = views._read_csv(
            b"Name;Score\nAarav;80\nDiya;90\n"
        )

        self.assertEqual(len(dataframe), 2)
        self.assertEqual(dataframe.iloc[0]["Name"], "Aarav")

    def test_reads_utf8_unicode_values(self):
        dataframe, encoding = views._read_csv(
            "Name,Score\nAndré,80\nÉmilie,90\n".encode("utf-8")
        )

        self.assertEqual(dataframe.iloc[0]["Name"], "André")
        self.assertEqual(dataframe.iloc[1]["Name"], "Émilie")

    def test_rejects_empty_bytes(self):
        with self.assertRaises(ValueError):
            views._read_csv(b"")

    def test_rejects_blank_column_name(self):
        with self.assertRaises(ValueError):
            views._read_csv(b"Name,,Score\nAarav,1,80\n")

    def test_rejects_duplicate_column_names(self):
        with self.assertRaises(ValueError):
            views._read_csv(b"Name,name,Score\nAarav,A,80\n")


class CleaningEngineTests(TestCase):

    def setUp(self):
        self.dataframe = pd.DataFrame({
            "Name": [" Aarav ", "Diya", "Diya"],
            "Score": [80, 85, 85],
        })

    def test_default_cleaning_trims_and_removes_duplicates(self):
        cleaned, report, trimmed, duplicates = views._clean_dataset(
            self.dataframe
        )

        self.assertEqual(len(cleaned), 2)
        self.assertEqual(trimmed, 1)
        self.assertEqual(duplicates, 1)
        self.assertEqual(cleaned.iloc[0]["Name"], "Aarav")

    def test_can_disable_both_cleaning_options(self):
        cleaned, report, trimmed, duplicates = views._clean_dataset(
            self.dataframe,
            trim_whitespace=False,
            remove_duplicates=False,
        )

        self.assertEqual(len(cleaned), 3)
        self.assertEqual(trimmed, 0)
        self.assertEqual(duplicates, 0)
        self.assertEqual(cleaned.iloc[0]["Name"], " Aarav ")

    def test_cleaning_does_not_modify_original_dataframe(self):
        original = self.dataframe.copy(deep=True)

        views._clean_dataset(self.dataframe)

        pd.testing.assert_frame_equal(self.dataframe, original)

    def test_missing_values_are_not_filled(self):
        dataframe = pd.DataFrame({
            "Name": ["Aarav", "Diya"],
            "Score": [80, None],
        })

        cleaned, report, trimmed, duplicates = views._clean_dataset(
            dataframe
        )

        self.assertEqual(int(cleaned["Score"].isna().sum()), 1)

    def test_outliers_are_not_removed(self):
        dataframe = pd.DataFrame({
            "Score": [80, 85, 90, 95, 100, 500],
        })

        cleaned, report, trimmed, duplicates = views._clean_dataset(
            dataframe
        )

        self.assertEqual(len(cleaned), 6)
        self.assertIn(500, cleaned["Score"].tolist())


class UploadViewTests(CSVAnalyzerTestBase):

    def test_upload_page_requires_login(self):
        self.client.logout()

        response = self.client.get(
            reverse("csv_analyzer:home")
        )

        self.assertEqual(response.status_code, 302)

    def test_valid_upload_redirects_to_preview(self):
        response = self.upload_valid_csv()

        self.assertRedirects(
            response,
            reverse("csv_analyzer:preview"),
        )

        self.assertTrue(
            self.client.session.get("csv_analyzer_upload_id")
        )

    def test_upload_rejects_non_csv_file(self):
        response = self.client.post(
            reverse("csv_analyzer:upload"),
            {
                "csv_file": self.make_csv(
                    "Name,Score\nAarav,80\n",
                    filename="test.txt",
                )
            },
        )

        self.assertEqual(response.status_code, 400)

    def test_upload_rejects_empty_file(self):
        empty_file = SimpleUploadedFile(
            "empty.csv",
            b"",
            content_type="text/csv",
        )

        response = self.client.post(
            reverse("csv_analyzer:upload"),
            {"csv_file": empty_file},
        )

        self.assertEqual(response.status_code, 400)

    def test_upload_rejects_file_over_size_limit(self):
        large_content = b"A" * (views.MAX_UPLOAD_BYTES + 1)

        large_file = SimpleUploadedFile(
            "large.csv",
            large_content,
            content_type="text/csv",
        )

        response = self.client.post(
            reverse("csv_analyzer:upload"),
            {"csv_file": large_file},
        )

        self.assertEqual(response.status_code, 400)

    def test_upload_rejects_too_many_rows(self):
        dataframe = pd.DataFrame({
            "Name": ["Aarav", "Diya", "Rohan"],
            "Score": [80, 90, 85],
        })

        with (
            patch.object(views, "MAX_ROWS", 2),
            patch.object(
                views,
                "_read_csv",
                return_value=(dataframe, "utf-8"),
            ),
        ):
            response = self.client.post(
                reverse("csv_analyzer:upload"),
                {
                    "csv_file": self.make_csv(
                        "Name,Score\nAarav,80\n"
                    )
                },
            )

        self.assertEqual(response.status_code, 400)

    def test_upload_rejects_too_many_columns(self):
        dataframe = pd.DataFrame({
            "A": [1],
            "B": [2],
            "C": [3],
        })

        with (
            patch.object(views, "MAX_COLUMNS", 2),
            patch.object(
                views,
                "_read_csv",
                return_value=(dataframe, "utf-8"),
            ),
        ):
            response = self.client.post(
                reverse("csv_analyzer:upload"),
                {
                    "csv_file": self.make_csv(
                        "A,B\n1,2\n"
                    )
                },
            )

        self.assertEqual(response.status_code, 400)

    def test_upload_rejects_missing_file(self):
        response = self.client.post(
            reverse("csv_analyzer:upload"),
            {},
        )

        self.assertEqual(response.status_code, 400)


class DownloadAndSessionTests(CSVAnalyzerTestBase):

    def test_preview_requires_an_uploaded_file(self):
        response = self.client.get(
            reverse("csv_analyzer:preview")
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "csv_analyzer/home.html"
        )
        self.assertContains(
            response,
            "Your temporary upload has expired. Please upload again."
        )

    def test_cleaned_csv_download(self):
        self.upload_valid_csv()

        response = self.client.get(
            reverse("csv_analyzer:download_cleaned_csv")
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("text/csv", response["Content-Type"])

        dataframe = pd.read_csv(BytesIO(response.content))

        self.assertEqual(len(dataframe), 2)

    def test_report_download(self):
        self.upload_valid_csv()

        response = self.client.get(
            reverse("csv_analyzer:download_analysis_report")
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("END OF REPORT", response.content.decode("utf-8"))

    def test_cleaning_is_automatic_for_download(self):
        self.client.post(
            reverse("csv_analyzer:upload"),
            {
                "csv_file": self.make_csv(
                    "Name,Score\n Aarav ,80\nDiya,90\nDiya,90\n"
                )
            },
        )

        response = self.client.get(
            reverse("csv_analyzer:download_cleaned_csv")
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("text/csv", response["Content-Type"])
        self.assertIn(
            'filename="analyzed_dataset.csv"',
            response["Content-Disposition"],
        )

        dataframe = pd.read_csv(BytesIO(response.content))

        self.assertEqual(len(dataframe), 2)
        self.assertEqual(dataframe.iloc[0]["Name"], "Aarav")

    def test_user_cannot_access_another_users_upload(self):
        self.upload_valid_csv()

        self.client.logout()

        another_user = User.objects.create_user(
            username="another_csv_user",
            password="AnotherPassword123!",
        )

        self.client.login(
            username="another_csv_user",
            password="AnotherPassword123!",
        )

        response = self.client.get(
            reverse("csv_analyzer:download_cleaned_csv")
        )

        self.assertEqual(response.status_code, 404)

    def test_expired_csv_files_are_removed(self):
        user_dir = self.upload_root / str(self.user.pk)
        user_dir.mkdir(parents=True, exist_ok=True)

        expired_file = user_dir / "expired.csv"
        recent_file = user_dir / "recent.csv"
        other_file = user_dir / "notes.txt"

        expired_file.write_text("A,B\n1,2\n")
        recent_file.write_text("A,B\n3,4\n")
        other_file.write_text("Keep this file")

        old_time = time.time() - (3 * 60 * 60)
        os.utime(expired_file, (old_time, old_time))

        views._cleanup_expired_uploads()

        self.assertFalse(expired_file.exists())
        self.assertTrue(recent_file.exists())
        self.assertTrue(other_file.exists())
