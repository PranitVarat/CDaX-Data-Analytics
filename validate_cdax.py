
import pandas as pd
import os

FILE_PATH = r"D:\pranit\CDaX PowerBI Data.xlsx"
OUTPUT_FOLDER = r"D:\pranit\CDAX_Validation_Reports"


def check_missing_values(data):
    issues = []

    for sheet, df in data.items():
        for column in df.columns:

            # Blank completion date is expected for incomplete videos
            if sheet == "Video_Progress" and column == "completed_on":
                continue

            count = df[column].isna().sum()

            if count > 0:
                severity = "Medium" if sheet == "Sheet1" else "Low"

                issues.append({
                    "Severity": severity,
                    "Sheet": sheet,
                    "Issue": f"Missing values in {column}",
                    "Count": int(count)
                })

    return issues


def check_duplicate_records(data):
    issues = []

    for sheet, df in data.items():
        count = df.duplicated().sum()

        if count > 0:
            issues.append({
                "Severity": "High",
                "Sheet": sheet,
                "Issue": "Duplicate records found",
                "Count": int(count)
            })

    return issues


def check_primary_keys(data):
    issues = []

    id_columns = {
        "Users": ["id"],
        "Courses": ["id"],
        "Modules": ["id"],
        "Videos": ["id"],
        "Purchases": ["id"],
        "Favorites": ["id"],
        "Video_Progress": ["id"],
        "User_Streaks": ["user_id", "course_id", "streak_date"]
    }

    for sheet, columns in id_columns.items():
        df = data[sheet]

        count = df.duplicated(subset=columns).sum()

        if count > 0:
            issues.append({
                "Severity": "High",
                "Sheet": sheet,
                "Issue": f"Duplicate key: {columns}",
                "Count": int(count)
            })

    return issues


def check_foreign_keys(data):
    issues = []

    relationships = [
        ("Modules", "course_id", "Courses", "id"),
        ("Videos", "module_id", "Modules", "id"),
        ("Purchases", "user_id", "Users", "id"),
        ("Purchases", "course_id", "Courses", "id"),
        ("Favorites", "user_id", "Users", "id"),
        ("Favorites", "course_id", "Courses", "id"),
        ("Video_Progress", "user_id", "Users", "id"),
        ("Video_Progress", "video_id", "Videos", "id"),
        ("User_Streaks", "user_id", "Users", "id"),
        ("User_Streaks", "course_id", "Courses", "id")
    ]

    for child, column, parent, parent_column in relationships:

        invalid = (
            data[child][column].notna()
            & ~data[child][column].isin(
                data[parent][parent_column].dropna()
            )
        ).sum()

        if invalid > 0:
            issues.append({
                "Severity": "High",
                "Sheet": child,
                "Issue": f"Invalid reference in {column}",
                "Count": int(invalid)
            })

    return issues


def check_purchase_dates(data):
    users = data["Users"].copy()
    purchases = data["Purchases"].copy()

    users["created_at"] = pd.to_datetime(
        users["created_at"], errors="coerce"
    )

    purchases["purchased_on"] = pd.to_datetime(
        purchases["purchased_on"], errors="coerce"
    )

    merged = purchases.merge(
        users[["id", "created_at"]],
        left_on="user_id",
        right_on="id",
        how="left"
    )

    invalid = (
        merged["purchased_on"].notna()
        & merged["created_at"].notna()
        & (merged["purchased_on"] < merged["created_at"])
    ).sum()

    if invalid > 0:
        return [{
            "Severity": "High",
            "Sheet": "Purchases",
            "Issue": "Purchase before registration",
            "Count": int(invalid)
        }]

    return []


def validate_data(data):
    issues = []

    issues.extend(check_missing_values(data))
    issues.extend(check_duplicate_records(data))
    issues.extend(check_primary_keys(data))
    issues.extend(check_foreign_keys(data))
    issues.extend(check_purchase_dates(data))

    return pd.DataFrame(
        issues,
        columns=["Severity", "Sheet", "Issue", "Count"]
    )


def validate_cdax():
    data = pd.read_excel(FILE_PATH, sheet_name=None)

    report = validate_data(data)

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    report_path = os.path.join(
        OUTPUT_FOLDER,
        "Automated_Validation_Error_Report.csv"
    )

    report.to_csv(report_path, index=False)

    print("CDAX validation completed!")
    print("Total findings:", len(report))
    print("Report saved at:", report_path)

    return report


if __name__ == "__main__":
    result = validate_cdax()
    print(result)
