#ulils.py
import json
import pickle
import numpy as np

__locations = None
__data_columns = None
__model = None

def price_predict(total_sqft, bath, balcony, bhk, location, area_type):
    loc_index = -1
    if __data_columns and location:
        try:
            loc_index = __data_columns.index(location.lower())
        except ValueError:
            loc_index = -1

    area_types = ['Carpet Area', 'Built-up Area', 'Super built-up Area', 'Plot Area']
    if area_type not in area_types:
        raise ValueError(f"Area_Type '{area_type}' is invalid. Must be one of {area_types}")

    x = np.zeros(len(__data_columns))
    x[0] = total_sqft
    x[1] = bath
    x[2] = balcony
    x[3] = bhk
    x[-1] = area_types.index(area_type)

    if loc_index >= 0:
        x[loc_index] = 1

    return round(__model.predict([x])[0], 2)

def get_location_name():
    return __locations

def load_saved_artifacts():
    print('Loading saved artifacts....')
    global __data_columns, __locations, __model

    with open('artifacts/column.json', 'r') as f:
        __data_columns = json.load(f)["data_columns"]
        __locations = __data_columns[4:-1]

    with open('artifacts/BGP_regression.pkl', 'rb') as f:
        __model = pickle.load(f)

    print('Artifacts loaded ....')
