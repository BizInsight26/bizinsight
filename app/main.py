from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import logging

import pandas as pd
from fastapi import Form

from src.models.uploaded_forecasting import (
    forecast_uploaded_sales
)

from fastapi import UploadFile, File, HTTPException
from src.pipeline import (
    run_business_analysis,
    run_sales_forecast
)

from src.models.forecast_recommendations import (
    generate_forecast_recommendations
)

from app.serializers import serialize_results

app = FastAPI(
    title="BizInsight API",
    description="AI-powered business analysis, sales forecasting and recommendations.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def root():
    return {
        "message": "Welcome to BizInsight API",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/api/analyze", tags=["Business Analysis"])
def analyze_dataset(file: UploadFile = File(...)):

    extension = Path(file.filename or "").suffix.lower()

    if extension not in [".csv", ".xlsx"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Please upload CSV or XLSX."
        )

    try:
        with TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / f"dataset{extension}"

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            results = run_business_analysis(file_path)

            return serialize_results(results)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logging.exception("Business analysis failed")

        raise HTTPException(
            status_code=500,
            detail="An error occurred during business analysis."
        )

    finally:
        file.file.close()


@app.get("/api/forecast", tags=["Sales Forecasting"])
def forecast_sales(store_id: str, days: int = 7):

    try:
        forecast = run_sales_forecast(store_id, days)

        results = {
            "store_id": store_id,
            "model": "Random Forest",
            "forecast_days": days,
            "start_date": forecast["Date"].min(),
            "end_date": forecast["Date"].max(),
            "total_predicted_sales": round(
                forecast["PredictedSales"].sum(), 2
            ),
            "average_daily_sales": round(
                forecast["PredictedSales"].mean(), 2
            ),
            "predictions": forecast
        }

        return serialize_results(results)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logging.exception("Sales forecasting failed")

        raise HTTPException(
            status_code=500,
            detail="An error occurred during forecasting."
        )
    
@app.post("/api/forecast/upload", tags=["Sales Forecasting"])
def forecast_uploaded_dataset(
        file: UploadFile = File(...),
        store_id: str = Form(...),
        days: int = Form(7)
    ):

        try:
            extension = Path(file.filename or "").suffix.lower()

            if extension not in [".csv", ".xlsx"]:
                raise ValueError(
                    "Unsupported file format. Please upload CSV or XLSX."
                )

            if extension == ".csv":
                data = pd.read_csv(file.file)
            else:
                data = pd.read_excel(file.file)

            data = data.rename(columns={
                "Transaction Date": "Date",
                "Sales Amount": "Sales"
            })

            result = forecast_uploaded_sales(
                data,
                store_id,
                days
            )

            forecast = result["predictions"]

            recommendations = generate_forecast_recommendations(
                forecast,
                result["historical_sales"],
                store_id
            )

            response = {
                "store_id": store_id,
                "model": "Random Forest",
                "source": "uploaded_dataset",
                "forecast_days": days,
                "start_date": forecast["Date"].min(),
                "end_date": forecast["Date"].max(),
                "total_predicted_sales": round(
                    forecast["PredictedSales"].sum(), 2
                ),
                "average_daily_sales": round(
                    forecast["PredictedSales"].mean(), 2
                ),
                "predictions": forecast,
                "historical_sales": result["historical_sales"],
                "evaluation": result["evaluation"],
                "recommendations": recommendations
            }

            return serialize_results(response)

        except ValueError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error)
            )

        except Exception:
            logging.exception("Uploaded forecasting failed")

            raise HTTPException(
                status_code=500,
                detail="An error occurred during uploaded-data forecasting."
            )

        finally:
            file.file.close()