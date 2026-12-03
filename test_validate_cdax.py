
import pandas as pd
import validate_cdax


def sample_data():

    return {
        "Users": pd.DataFrame({
            "id": [1, 2],
            "created_at": ["2026-01-01", "2026-01-02"]
        }),

        "Courses": pd.DataFrame({
            "id": [1, 2]
        }),

        "Modules": pd.DataFrame({
            "id": [1],
            "course_id": [1]
        }),

        "Videos": pd.DataFrame({
            "id": [1],
            "module_id": [1]
        }),

        "Purchases": pd.DataFrame({
            "id": [1],
            "user_id": [1],
            "course_id": [1],
            "purchased_on": ["2026-01-02"]
        }),

        "Favorites": pd.DataFrame({
            "id": [1],
            "user_id": [1],
            "course_id": [1]
        }),

        "Video_Progress": pd.DataFrame({
            "id": [1],
            "user_id": [1],
            "video_id": [1],
            "completed_on": [None]
        }),

        "User_Streaks": pd.DataFrame({
            "user_id": [1],
            "course_id": [1],
            "streak_date": ["2026-01-02"]
        })
    }


def test_missing_values():

    data = sample_data()

    data["Users"]["created_at"] = None

    result = validate_cdax.check_missing_values(data)

    assert len(result) == 1
    assert result[0]["Count"] == 2


def test_duplicate_records():

    data = sample_data()

    data["Users"] = pd.concat(
        [data["Users"], data["Users"].iloc[[0]]],
        ignore_index=True
    )

    result = validate_cdax.check_duplicate_records(data)

    assert len(result) == 1
    assert result[0]["Count"] == 1


def test_duplicate_primary_keys():

    data = sample_data()

    data["Users"] = pd.DataFrame({
        "id": [1, 1],
        "created_at": ["2026-01-01", "2026-01-02"]
    })

    result = validate_cdax.check_primary_keys(data)

    assert len(result) == 1
    assert result[0]["Sheet"] == "Users"


def test_foreign_key_validation():

    data = sample_data()

    data["Purchases"]["user_id"] = 99

    result = validate_cdax.check_foreign_keys(data)

    assert len(result) == 1
    assert result[0]["Count"] == 1


def test_purchase_date_validation():

    data = sample_data()

    data["Purchases"]["purchased_on"] = "2025-12-30"

    result = validate_cdax.check_purchase_dates(data)

    assert len(result) == 1
    assert result[0]["Count"] == 1
