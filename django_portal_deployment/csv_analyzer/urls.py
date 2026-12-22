from django.urls import path
from . import views

app_name = "csv_analyzer"

urlpatterns = [
    path("", views.home, name="home"),
    path("upload/", views.upload, name="upload"),
    path("preview/", views.preview, name="preview"),
    path("download/cleaned/", views.download_cleaned_csv, name="download_cleaned_csv"),
    path("download/report/", views.download_analysis_report, name="download_analysis_report"),
    path("cleaning-options/", views.update_cleaning_options, name="update_cleaning_options"),
]