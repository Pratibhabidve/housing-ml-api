import joblib

trained_model = joblib.load("model.pkl")


def get_house_price(house_details):
    """Returns predicted house price based on given details."""

    house_data = [[
        house_details.square_footage,
        house_details.bedrooms,
        house_details.bathrooms,
        house_details.year_built,
        house_details.lot_size,
        house_details.distance_to_city_center,
        house_details.school_rating
    ]]

    predicted_price = trained_model.predict(house_data)

    return float(predicted_price[0])


def get_model_details():
    """Returns basic information about trained model."""

    return {
        "model_name": "Linear Regression",
        "coefficients": trained_model.coef_.tolist(),
        "intercept": float(trained_model.intercept_)
    }