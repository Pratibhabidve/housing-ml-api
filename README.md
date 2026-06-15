# Housing Price Prediction API

## About This Project

The goal is to predict house prices based on property details such as square footage, bedrooms, bathrooms, lot size, distance from the city center, and school rating.

The model is trained using the provided housing dataset and exposed through REST APIs.

## Tech Stack

* Python 3.12
* FastAPI
* Scikit-learn
* Pandas
* Joblib

## Features

### Health Check

Simple endpoint to verify the application is running.

Endpoint:

GET /health

### Model Information

Returns basic information about the trained model including coefficients and intercept values.

Endpoint:

GET /model-info

### Price Prediction

Accepts house details and returns the predicted house price.

Endpoint:

POST /predict

Sample Request:

```json
{
  "square_footage": 1550,
  "bedrooms": 3,
  "bathrooms": 2,
  "year_built": 1997,
  "lot_size": 6800,
  "distance_to_city_center": 4.1,
  "school_rating": 7.6
}
```

Sample Response:

```json
{
  "predicted_price": 324567.89
}
```

## Project Structure

housing-ml-api/

├── app/

│   ├── main.py

│   ├── schemas/

│   │   └── house_schema.py

│   ├── services/

│   │   └── prediction_service.py

├── data/

│   └── House Price Dataset.csv

├── scripts/

│   └── train_model.py

├── requirements.txt

├── Dockerfile

└── README.md

## Running the Project

### Create Virtual Environment

Windows

python -m venv venv

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Train the Model

python scripts/train_model.py

This will generate the model.pkl file used by the API.

### Start the API

uvicorn app.main:app --reload

Application URL:

http://localhost:8000

Swagger Documentation:

http://localhost:8000/docs

## Running with Docker

Build Image

docker build -t housing-ml-api .

Run Container

docker run -p 8000:8000 housing-ml-api

Swagger Documentation

http://localhost:8000/docs