import pickle
from pathlib import Path

import pandas as pd

MODEL_DIR = Path(__file__).resolve().parents[2] / "pickle"
MODEL_VERSION = "1.0.0"

with open(MODEL_DIR / "energy_use.pkl", "rb") as f:
    model_energy = pickle.load(f)

with open(MODEL_DIR / "greenhouse_gas_emission.pkl", "rb") as f:
    model_gas_emission = pickle.load(f)

with open(MODEL_DIR / "binary_encoder.pkl", "rb") as f:
    encoder = pickle.load(f)


def construct_features(data):
    building = pd.DataFrame(
        data={
            "YearBuilt": data.YearBuilt,
            "NumberofBuildings": data.NumberofBuildings,
            "NumberofFloors": data.NumberofFloors,
            "ListOfAllPropertyUseTypes": data.ListOfAllPropertyUseTypes,
            "PropertyGFATotal": data.PropertyGFATotal,
            "PrimaryPropertyType": data.PrimaryPropertyType,
            "LargestPropertyUseType": data.LargestPropertyUseType,
            "SecondLargestPropertyUseType": data.SecondLargestPropertyUseType,
            "ThirdLargestPropertyUseType": data.ThirdLargestPropertyUseType,
        },
        index=[0],
    )

    building_encoded_value = encoder.transform(
        building[
            [
                "PrimaryPropertyType",
                "LargestPropertyUseType",
                "SecondLargestPropertyUseType",
                "ThirdLargestPropertyUseType",
            ]
        ]
    )

    building = pd.concat([building, building_encoded_value], axis=1)

    building["BuildingAge"] = 2026 - building["YearBuilt"]
    building["NumberofUseTypes"] = (
        building["ListOfAllPropertyUseTypes"].str.split(",").apply(len)
    )
    building["GFAbyFloor"] = building["PropertyGFATotal"] / building["NumberofFloors"]

    features = building[
        [
            "BuildingAge",
            "NumberofBuildings",
            "NumberofFloors",
            "NumberofUseTypes",
            "PropertyGFATotal",
            "LargestPropertyUseType_0",
            "LargestPropertyUseType_1",
            "LargestPropertyUseType_2",
            "LargestPropertyUseType_3",
            "LargestPropertyUseType_4",
            "LargestPropertyUseType_5",
            "SecondLargestPropertyUseType_0",
            "SecondLargestPropertyUseType_1",
            "SecondLargestPropertyUseType_2",
            "SecondLargestPropertyUseType_3",
            "SecondLargestPropertyUseType_4",
            "SecondLargestPropertyUseType_5",
            "ThirdLargestPropertyUseType_0",
            "ThirdLargestPropertyUseType_1",
            "ThirdLargestPropertyUseType_2",
            "ThirdLargestPropertyUseType_3",
            "ThirdLargestPropertyUseType_4",
            "ThirdLargestPropertyUseType_5",
            "GFAbyFloor",
        ]
    ]

    return features


def predict_value(data, model):
    prediction = model.predict(construct_features(data))
    return 10 ** prediction[0]
