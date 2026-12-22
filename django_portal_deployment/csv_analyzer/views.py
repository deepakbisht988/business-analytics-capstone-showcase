
import csv
import tempfile
import time
import uuid

from io import BytesIO, StringIO
from pathlib import Path

import pandas as pd

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.utils.text import get_valid_filename
from django.views.decorators.http import require_POST


MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB
MAX_ROWS = 100_000
MAX_COLUMNS = 200

UPLOAD_ROOT = (
    Path(tempfile.gettempdir()) / "business_analytics_csv_analyzer"
)



def _clean_dataset(
    dataframe,
    trim_whitespace=True,
    remove_duplicates=True,
):
    """
    Clean a separate copy using user-selected options.
    Missing values and outliers are never automatically modified.
    """

    cleaned = dataframe.copy()
    cleaning_report = []

    # 1. Optional whitespace trimming
    trimmed_cells = 0

    if trim_whitespace:
        for column in cleaned.columns:
            original = cleaned[column]

            if (
                pd.api.types.is_object_dtype(original)
                or pd.api.types.is_string_dtype(original)
            ):
                trimmed = original.map(
                    lambda value: value.strip()
                    if isinstance(value, str)
                    else value
                )

                trimmed_cells += sum(
                    1
                    for old, new in zip(original, trimmed)
                    if isinstance(old, str) and old != new
                )

                cleaned[column] = trimmed

        cleaning_report.append({
            "title": "Whitespace trimming",
            "details": (
                f"Removed leading/trailing spaces from "
                f"{trimmed_cells} text values."
            ),
            "status": "Applied",
        })

    else:
        cleaning_report.append({
            "title": "Whitespace trimming",
            "details": "Whitespace trimming was not selected.",
            "status": "Skipped",
        })

    # 2. Optional duplicate removal
    duplicate_count = int(cleaned.duplicated().sum())

    if remove_duplicates:
        if duplicate_count:
            cleaned = cleaned.drop_duplicates().copy()

        cleaning_report.append({
            "title": "Duplicate row removal",
            "details": (
                f"Removed {duplicate_count} exact duplicate rows."
            ),
            "status": "Applied",
        })

    else:
        cleaning_report.append({
            "title": "Duplicate row removal",
            "details": (
                f"{duplicate_count} exact duplicate rows found. "
                "No rows were removed."
            ),
            "status": "Skipped",
        })

    # 3. Report missing values without filling them
    for column in cleaned.columns:
        count = int(cleaned[column].isna().sum())

        if count:
            cleaning_report.append({
                "title": f"Missing values: {column}",
                "details": (
                    f"{count} missing values found. "
                    "Review before choosing how to handle them."
                ),
                "status": "Needs review",
            })

    # 4. Detect possible numeric outliers without removing them
    for column in cleaned.select_dtypes(include="number").columns:
        values = cleaned[column].dropna()

        if len(values) < 4 or values.nunique() < 2:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        if iqr == 0:
            continue

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outlier_count = int(
            (
                (values < lower_bound)
                | (values > upper_bound)
            ).sum()
        )

        if outlier_count:
            cleaning_report.append({
                "title": f"Possible outliers: {column}",
                "details": (
                    f"{outlier_count} values fall outside "
                    "the IQR outlier boundaries. "
                    "No values were removed."
                ),
                "status": "Needs review",
            })

    return cleaned, cleaning_report, trimmed_cells, (
        duplicate_count if remove_duplicates else 0
    )



def _get_cleaning_options(request):
    """Get the user's cleaning preferences from the session."""

    return {
        "trim_whitespace": request.session.get(
            "csv_analyzer_trim_whitespace",
            True,
        ),
        "remove_duplicates": request.session.get(
            "csv_analyzer_remove_duplicates",
            True,
        ),
    }



def _get_upload_path(user, upload_id):
    """Build a safe, user-specific temporary file path."""
    try:
        safe_id = uuid.UUID(str(upload_id))
    except (ValueError, TypeError, AttributeError):
        return None

    return UPLOAD_ROOT / str(user.pk) / f"{safe_id}.csv"



def _cleanup_expired_uploads():
    """
    Delete CSV uploads older than two hours.
    Only clean files inside the analyzer's own temporary directory.
    """

    if not UPLOAD_ROOT.exists():
        return

    expiry_seconds = 2 * 60 * 60
    current_time = time.time()

    try:
        for user_dir in UPLOAD_ROOT.iterdir():

            if user_dir.is_symlink() or not user_dir.is_dir():
                continue

            for file_path in user_dir.iterdir():

                if file_path.is_symlink() or not file_path.is_file():
                    continue

                if file_path.suffix.lower() != ".csv":
                    continue

                try:
                    file_age = current_time - file_path.stat().st_mtime

                    if file_age > expiry_seconds:
                        file_path.unlink()

                except OSError:
                    continue

            try:
                user_dir.rmdir()
            except OSError:
                pass

    except OSError:
        pass



def _read_csv(raw_bytes):
    """Read CSV with encoding and delimiter detection and validate headers."""

    if not raw_bytes:
        raise ValueError("The uploaded CSV file is empty.")

    last_error = None

    for encoding in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            text = raw_bytes.decode(encoding)

            try:
                dialect = csv.Sniffer().sniff(
                    text[:8192],
                    delimiters=",;\t|"
                )
            except csv.Error:
                raise ValueError(
                    "Could not detect the CSV delimiter."
                )

            reader = csv.reader(
                StringIO(text),
                dialect=dialect
            )

            headers = next(reader, None)

            if not headers:
                raise ValueError("The CSV has no column headers.")

            headers = [header.strip() for header in headers]

            if any(not header for header in headers):
                raise ValueError(
                    "The CSV contains a blank column name."
                )

            normalized_headers = [
                header.casefold() for header in headers
            ]

            if len(normalized_headers) != len(set(normalized_headers)):
                raise ValueError(
                    "The CSV contains duplicate column names."
                )

            dataframe = pd.read_csv(
                BytesIO(raw_bytes),
                sep=dialect.delimiter,
                encoding=encoding,
                on_bad_lines="error",
            )

            if dataframe.empty:
                raise ValueError(
                    "The CSV must contain at least one data row."
                )

            dataframe.columns = headers

            return dataframe, encoding

        except UnicodeDecodeError as exc:
            last_error = exc
            continue

        except (pd.errors.ParserError, pd.errors.EmptyDataError) as exc:
            raise ValueError(
                "The CSV has an invalid structure. Check its rows and delimiters."
            ) from exc

    raise ValueError(
        "Unable to decode this CSV. Please use UTF-8 or a supported encoding."
    ) from last_error


@login_required
def home(request):
    _cleanup_expired_uploads()
    return render(request, "csv_analyzer/home.html")


@login_required
@require_POST
def upload(request):
    _cleanup_expired_uploads()
    uploaded_file = request.FILES.get("csv_file")

    if not uploaded_file:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "Please select a CSV file."},
            status=400,
        )

    if not uploaded_file.name.lower().endswith(".csv"):
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "Only CSV files are supported."},
            status=400,
        )

    if uploaded_file.size > MAX_UPLOAD_BYTES:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "File size cannot exceed 10 MB."},
            status=400,
        )

    raw_bytes = uploaded_file.read()

    if not raw_bytes:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The uploaded file is empty."},
            status=400,
        )

    try:
        dataframe, encoding = _read_csv(raw_bytes)
    except ValueError as exc:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": str(exc)},
            status=400,
        )

    if dataframe.empty:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The CSV must contain at least one data row."},
            status=400,
        )

    if dataframe.columns.duplicated().any():
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The CSV contains duplicate column names."},
            status=400,
        )


    if len(dataframe) > MAX_ROWS:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The CSV cannot contain more than 100,000 rows."},
            status=400,
        )

    if len(dataframe.columns) > MAX_COLUMNS:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The CSV cannot contain more than 200 columns."},
            status=400,
        )

    # Remove the previous temporary upload for this user.
    old_id = request.session.get("csv_analyzer_upload_id")
    old_path = _get_upload_path(request.user, old_id)

    if old_path and old_path.exists():
        old_path.unlink()

    # Generate an unpredictable filename; never use the original
    # uploaded filename as a filesystem path.
    upload_id = str(uuid.uuid4())
    upload_path = _get_upload_path(request.user, upload_id)

    upload_path.parent.mkdir(parents=True, exist_ok=True)
    upload_path.write_bytes(raw_bytes)

    # Store only upload metadata in the session.
    request.session["csv_analyzer_upload_id"] = upload_id
    request.session["csv_analyzer_filename"] = (
        uploaded_file.name.replace("\\", "/").rsplit("/", 1)[-1]
    )
    request.session["csv_analyzer_encoding"] = encoding
    request.session.set_expiry(3600)

    return redirect("csv_analyzer:preview")


@login_required
@require_POST
def update_cleaning_options(request):
    _cleanup_expired_uploads()

    upload_id = request.session.get("csv_analyzer_upload_id")
    upload_path = _get_upload_path(request.user, upload_id)

    if not upload_path or not upload_path.is_file():
        return redirect("csv_analyzer:home")

    request.session["csv_analyzer_trim_whitespace"] = (
        request.POST.get("trim_whitespace") == "on"
    )

    request.session["csv_analyzer_remove_duplicates"] = (
        request.POST.get("remove_duplicates") == "on"
    )

    return redirect("csv_analyzer:preview")


@login_required
def preview(request):
    _cleanup_expired_uploads()
    upload_id = request.session.get("csv_analyzer_upload_id")
    upload_path = _get_upload_path(request.user, upload_id)

    if not upload_path or not upload_path.is_file():
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "Your temporary upload has expired. Please upload again."},
        )

    try:
        dataframe, encoding = _read_csv(upload_path.read_bytes())
    except ValueError:
        return render(
            request,
            "csv_analyzer/home.html",
            {"error": "The temporary CSV could not be read. Please upload again."},
        )


    # Overall dataset profiling
    total_rows = len(dataframe)
    total_columns = len(dataframe.columns)

    missing_cells = int(dataframe.isna().sum().sum())
    total_cells = total_rows * total_columns

    duplicate_rows = int(dataframe.duplicated().sum())

    complete_rows = int(
        dataframe.dropna().shape[0]
    )

    # Profile every column
    column_profiles = []

    for column in dataframe.columns:
        series = dataframe[column]

        missing_count = int(series.isna().sum())
        unique_count = int(series.nunique())

        if pd.api.types.is_numeric_dtype(series):
            column_type = "Numeric"

            numeric_values = series.dropna()

            if len(numeric_values) > 0:
                minimum = round(float(numeric_values.min()), 2)
                maximum = round(float(numeric_values.max()), 2)
                mean = round(float(numeric_values.mean()), 2)
                median = round(float(numeric_values.median()), 2)
            else:
                minimum = maximum = mean = median = None

        elif pd.api.types.is_bool_dtype(series):
            column_type = "Boolean"
            minimum = maximum = mean = median = None

        else:
            column_type = "Text / Category"
            minimum = maximum = mean = median = None

        missing_percentage = (
            round((missing_count / total_rows) * 100, 2)
            if total_rows else 0
        )

        column_profiles.append({
            "name": str(column),
            "data_type": column_type,
            "missing_count": missing_count,
            "missing_percentage": missing_percentage,
            "unique_count": unique_count,
            "minimum": minimum,
            "maximum": maximum,
            "mean": mean,
            "median": median,
        })

    missing_percentage = (
        round((missing_cells / total_cells) * 100, 2)
        if total_cells else 0
    )

    cleaning_options = _get_cleaning_options(request)

    cleaned_dataframe, cleaning_report, trimmed_cells, removed_duplicates = (
        _clean_dataset(
            dataframe,
            trim_whitespace=cleaning_options["trim_whitespace"],
            remove_duplicates=cleaning_options["remove_duplicates"]
        )
    )

    # -----------------------------------------
    # Exploratory Data Analysis (EDA)
    # -----------------------------------------

    # Identify numeric columns
    numeric_columns = dataframe.select_dtypes(
        include="number"
    ).columns.tolist()

    # Exclude identifier-like columns from analytical statistics
    analysis_columns = []

    for column in numeric_columns:
        normalized_name = "".join(
            character.lower()
            for character in str(column)
            if character.isalnum()
        )

        is_identifier = (
            normalized_name == "id"
            or normalized_name.endswith("id")
            or normalized_name.endswith("identifier")
        )

        if not is_identifier:
            analysis_columns.append(column)

    # Numeric descriptive statistics
    numeric_analysis = []

    for column in analysis_columns:
        values = dataframe[column].dropna()

        if values.empty:
            continue

        numeric_analysis.append({
            "name": str(column),
            "count": int(values.count()),
            "mean": round(float(values.mean()), 2),
            "median": round(float(values.median()), 2),
            "std": (
                round(float(values.std()), 2)
                if len(values) > 1 else None
            ),
            "minimum": round(float(values.min()), 2),
            "maximum": round(float(values.max()), 2),
        })

    # Categorical frequency analysis
    categorical_analysis = []

    for column in dataframe.columns:
        if column in numeric_columns:
            continue

        frequencies = (
            dataframe[column]
            .dropna()
            .astype(str)
            .value_counts()
            .head(5)
        )

        categorical_analysis.append({
            "name": str(column),
            "unique_count": int(dataframe[column].nunique()),
            "top_values": [
                {
                    "value": str(value),
                    "count": int(count),
                }
                for value, count in frequencies.items()
            ],
        })

    # Pairwise Pearson correlations
    correlation_pairs = []

    if len(analysis_columns) >= 2:
        correlation_matrix = dataframe[
            analysis_columns
        ].corr(method="pearson")

        for i, first_column in enumerate(analysis_columns):
            for second_column in analysis_columns[i + 1:]:
                correlation = correlation_matrix.loc[
                    first_column, second_column
                ]

                if pd.isna(correlation):
                    continue

                correlation = float(correlation)

                absolute_correlation = abs(correlation)

                if absolute_correlation >= 0.8:
                    strength = "Very strong"
                elif absolute_correlation >= 0.6:
                    strength = "Strong"
                elif absolute_correlation >= 0.4:
                    strength = "Moderate"
                elif absolute_correlation >= 0.2:
                    strength = "Weak"
                else:
                    strength = "Very weak"

                direction = (
                    "Positive" if correlation > 0
                    else "Negative" if correlation < 0
                    else "No linear relationship"
                )

                correlation_pairs.append({
                    "first_column": str(first_column),
                    "second_column": str(second_column),
                    "correlation": round(correlation, 3),
                    "direction": direction,
                    "strength": strength,
                })


    # -----------------------------------------
    # Automatic chart data
    # -----------------------------------------

    numeric_histograms = []

    for column in analysis_columns:
        values = dataframe[column].dropna()

        # A distribution chart needs at least two distinct values.
        if len(values) < 2 or values.nunique() < 2:
            continue

        bin_count = min(
            10,
            max(3, int(len(values) ** 0.5))
        )

        grouped = pd.cut(
            values,
            bins=bin_count,
            include_lowest=True
        )

        frequencies = grouped.value_counts(sort=False)

        numeric_histograms.append({
            "name": str(column),
            "labels": [
                str(interval)
                for interval in frequencies.index
            ],
            "values": [
                int(count)
                for count in frequencies.values
            ],
        })

    # Categorical charts use the most frequent values
    categorical_charts = []

    for item in categorical_analysis:
        if not item["top_values"]:
            continue

        categorical_charts.append({
            "name": item["name"],
            "labels": [
                value["value"]
                for value in item["top_values"]
            ],
            "values": [
                value["count"]
                for value in item["top_values"]
            ],
        })

    chart_data = {
        "numeric_histograms": numeric_histograms,
        "categorical_charts": categorical_charts,
    }



    preview_rows = (
        dataframe.head(10)
        .fillna("")
        .astype(str)
        .values
        .tolist()
    )


    context = {
        "filename": request.session.get(
            "csv_analyzer_filename",
            "Uploaded CSV"
        ),
        "encoding": encoding,
        "total_rows": total_rows,
        "total_columns": total_columns,
        "columns": [str(column) for column in dataframe.columns],
        "preview_rows": preview_rows,

        # Automatic profiling
        "missing_cells": missing_cells,
        "missing_percentage": missing_percentage,
        "duplicate_rows": duplicate_rows,
        "complete_rows": complete_rows,
        "column_profiles": column_profiles,
        "cleaned_rows": len(cleaned_dataframe),
        "trimmed_cells": trimmed_cells,
        "removed_duplicates": removed_duplicates,
        "cleaning_report": cleaning_report,
        "numeric_analysis": numeric_analysis,
        "categorical_analysis": categorical_analysis,
        "correlation_pairs": correlation_pairs,
        "analysis_column_count": len(analysis_columns),
        "chart_data": chart_data,
        "trim_whitespace": cleaning_options["trim_whitespace"],
        "remove_duplicates": cleaning_options["remove_duplicates"],
    }


    return render(request, "csv_analyzer/preview.html", context)


@login_required
def download_cleaned_csv(request):
    _cleanup_expired_uploads()
    upload_id = request.session.get("csv_analyzer_upload_id")
    upload_path = _get_upload_path(request.user, upload_id)

    if not upload_path or not upload_path.is_file():
        return HttpResponse(
            "Your temporary upload has expired. Please upload again.",
            status=404,
            content_type="text/plain",
        )

    try:
        dataframe, encoding = _read_csv(upload_path.read_bytes())

        cleaning_options = _get_cleaning_options(request)

        cleaned_dataframe, cleaning_report, _, _ = _clean_dataset(
            dataframe,
            trim_whitespace=cleaning_options["trim_whitespace"],
            remove_duplicates=cleaning_options["remove_duplicates"]
        )

        csv_content = cleaned_dataframe.to_csv(
            index=False,
            encoding="utf-8-sig",
        )

        filename = get_valid_filename(
            request.session.get(
                "csv_analyzer_filename",
                "dataset.csv",
            )
        )

        response = HttpResponse(
            csv_content.encode("utf-8-sig"),
            content_type="text/csv; charset=utf-8",
        )

        response["Content-Disposition"] = (
            f'attachment; filename="cleaned_{filename}"'
        )

        return response

    except (ValueError, OSError):
        return HttpResponse(
            "Unable to generate the cleaned CSV. Please upload again.",
            status=400,
            content_type="text/plain",
        )


@login_required
def download_analysis_report(request):
    _cleanup_expired_uploads()
    upload_id = request.session.get("csv_analyzer_upload_id")
    upload_path = _get_upload_path(request.user, upload_id)

    if not upload_path or not upload_path.is_file():
        return HttpResponse(
            "Your temporary upload has expired. Please upload again.",
            status=404,
            content_type="text/plain",
        )

    try:
        dataframe, encoding = _read_csv(upload_path.read_bytes())

        cleaning_options = _get_cleaning_options(request)

        cleaned_dataframe, cleaning_report, trimmed_cells, removed_duplicates = (
            _clean_dataset(
                dataframe,
                trim_whitespace=cleaning_options["trim_whitespace"],
                remove_duplicates=cleaning_options["remove_duplicates"]
            )
        )

        report = []

        report.append("UNIVERSAL CSV DATA ANALYZER")
        report.append("=" * 50)
        report.append("")

        report.append(
            f"Filename: {request.session.get('csv_analyzer_filename', 'Uploaded CSV')}"
        )
        report.append(f"Detected encoding: {encoding}")
        report.append("")

        report.append("DATASET PROFILE")
        report.append("-" * 50)
        report.append(f"Total rows: {len(dataframe)}")
        report.append(f"Total columns: {len(dataframe.columns)}")
        report.append(
            f"Missing cells: {int(dataframe.isna().sum().sum())}"
        )
        report.append(
            f"Duplicate rows: {int(dataframe.duplicated().sum())}"
        )
        report.append(
            f"Complete rows: {int(dataframe.dropna().shape[0])}"
        )
        report.append("")

        report.append("CLEANING REPORT")
        report.append("-" * 50)
        report.append(f"Rows after cleaning: {len(cleaned_dataframe)}")
        report.append(f"Whitespace values cleaned: {trimmed_cells}")
        report.append(f"Duplicate rows removed: {removed_duplicates}")
        report.append(f"Whitespace trimming selected: {cleaning_options['trim_whitespace']}")
        report.append(f"Duplicate removal selected: {cleaning_options['remove_duplicates']}")
        report.append("")

        for item in cleaning_report:
            report.append(item["title"])
            report.append(item["details"])
            report.append(f"Status: {item['status']}")
            report.append("")

        report.append("NUMERIC DESCRIPTIVE STATISTICS(ORIGINAL DATA)")
        report.append("Identifier-like columns are excluded.")
        report.append("-" * 50)

        numeric_columns = dataframe.select_dtypes(
            include="number"
        ).columns.tolist()

        analysis_columns = []

        for column in numeric_columns:
            normalized_name = "".join(
                character.lower()
                for character in str(column)
                if character.isalnum()
            )

            if (
                normalized_name == "id"
                or normalized_name.endswith("id")
                or normalized_name.endswith("identifier")
            ):
                continue

            analysis_columns.append(column)

        for column in analysis_columns:
            values = dataframe[column].dropna()

            if values.empty:
                continue

            report.append(f"Column: {column}")
            report.append(f"Count: {len(values)}")
            report.append(f"Mean: {values.mean():.2f}")
            report.append(f"Median: {values.median():.2f}")
            report.append(f"Standard deviation: {values.std():.2f}")
            report.append(f"Minimum: {values.min()}")
            report.append(f"Maximum: {values.max()}")
            report.append("")

        report.append("CATEGORICAL FREQUENCY ANALYSIS (ORIGINAL DATA)")
        report.append("Text values are shown as originally uploaded.")
        report.append("-" * 50)

        for column in dataframe.columns:
            if column in numeric_columns:
                continue

            report.append(f"Column: {column}")
            report.append(
                f"Unique values: {dataframe[column].nunique()}"
            )

            frequencies = (
                dataframe[column]
                .dropna()
                .astype(str)
                .value_counts()
                .head(5)
            )

            for value, count in frequencies.items():
                report.append(f"{value}: {count}")

            report.append("")

        report.append("NUMERIC CORRELATION ANALYSIS")
        report.append("-" * 50)

        if len(analysis_columns) >= 2:
            correlation_matrix = dataframe[
                analysis_columns
            ].corr(method="pearson")

            for i, first_column in enumerate(analysis_columns):
                for second_column in analysis_columns[i + 1:]:
                    correlation = correlation_matrix.loc[
                        first_column, second_column
                    ]

                    if pd.isna(correlation):
                        continue

                    report.append(
                        f"{first_column} vs {second_column}: "
                        f"{correlation:.3f}"
                    )
        else:
            report.append(
                "Not enough numeric columns for correlation analysis."
            )

        report.append("")
        report.append("END OF REPORT")

        filename = get_valid_filename(
            request.session.get(
                "csv_analyzer_filename",
                "dataset.csv",
            )
        )

        report_filename = filename.rsplit(".", 1)[0] + "_analysis.txt"

        response = HttpResponse(
            "\n".join(report),
            content_type="text/plain; charset=utf-8",
        )

        response["Content-Disposition"] = (
            f'attachment; filename="{report_filename}"'
        )

        return response

    except (ValueError, OSError):
        return HttpResponse(
            "Unable to generate the analysis report. Please upload again.",
            status=400,
            content_type="text/plain",
        )
