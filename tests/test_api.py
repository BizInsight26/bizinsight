from pathlib import Path

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

project_dir = Path(__file__).resolve().parents[1]

dataset_path = (
    project_dir / "data/recent_retail/retail_sales_ml_apl.csv"
)


def test_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

    print("PASS: Health check")


def test_business_analysis():

    with open(dataset_path, "rb") as file:

        response = client.post(
            "/api/analyze",
            files={
                "file": (
                    dataset_path.name,
                    file,
                    "text/csv"
                )
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert data["metadata"]["total_records"] == 125751
    assert data["metadata"]["total_stores"] == 40
    assert len(data["analysis"]) == 12
    assert len(data["recommendations"]) == 736

    print("PASS: Business analysis API")


def test_forecast():

    response = client.get(
        "/api/forecast",
        params={"store_id": "STR-1006", "days": 7}
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["predictions"]) == 7
    assert data["total_predicted_sales"] == 12436.79

    print("PASS: Forecasting API")


def test_invalid_forecast():

    response = client.get(
        "/api/forecast",
        params={"store_id": "STR-9999", "days": 7}
    )

    assert response.status_code == 400

    response = client.get(
        "/api/forecast",
        params={"store_id": "STR-1006", "days": 31}
    )

    assert response.status_code == 400

    response = client.get(
        "/api/forecast",
        params={"store_id": "STR-1006", "days": 7.5}
    )

    assert response.status_code == 422

    print("PASS: Invalid forecasting inputs")


def test_invalid_upload():

    response = client.post(
        "/api/analyze",
        files={"file": ("invalid.txt", b"test", "text/plain")}
    )

    assert response.status_code == 400

    response = client.post(
        "/api/analyze",
        files={"file": ("invalid.csv", b"Name,Age\nJohn,25", "text/csv")}
    )

    assert response.status_code == 400

    print("PASS: Invalid file uploads")


if __name__ == "__main__":

    test_health()
    test_business_analysis()
    test_forecast()
    test_invalid_forecast()
    test_invalid_upload()

    print("\nAll API tests passed.")