import pickle
import datetime
import os
import pandas as pd
from enum import Enum
from fastapi import FastAPI
from pydantic import BaseModel, PositiveInt, ValidationError, Field


class PropertyType(str, Enum):
    """Types de propriété"""

    SMALL_AND_MID_SIZED_OFFICE = "Small- and Mid-Sized Office"
    OTHER = "Other"
    WAREHOUSE = "Warehouse"
    LARGE_OFFICE = "Large Office"
    K_12_SCHOOL = "K-12 School"
    MIXED_USE_PROPERTY = "Mixed Use Property"
    RETAIL_STORE = "Retail Store"
    HOTEL = "Hotel"
    WORSHIP_FACILITY = "Worship Facility"
    DISTRIBUTION_CENTER = "Distribution Center"
    SUPERMARKET_GROCERY_STORE = "Supermarket / Grocery Store"
    MEDICAL_OFFICE = "Medical Office"
    SELF_STORAGE_FACILITY = "Self-Storage Facility"
    UNIVERSITY = "University"
    SENIOR_CARE_COMMUNITY = "Senior Care Community"
    RESIDENCE_HALL = "Residence Hall"
    REFRIGERATED_WAREHOUSE = "Refrigerated Warehouse"
    RESTAURANT = "Restaurant"
    HOSPITAL = "Hospital"
    LABORATORY = "Laboratory"
    OFFICE = "Office"
    LOW_RISE_MULTIFAMILY = "Low-Rise Multifamily"


class BuildingUseTypeLargestProperty(str, Enum):
    """Type d'usage du bâtiment le plus grand"""

    OFFICE = "Office"
    NON_REFRIGERATED_WAREHOUSE = "Non-Refrigerated Warehouse"
    K_12_SCHOOL = "K-12 School"
    RETAIL_STORE = "Retail Store"
    OTHER = "Other"
    HOTEL = "Hotel"
    WORSHIP_FACILITY = "Worship Facility"
    DISTRIBUTION_CENTER = "Distribution Center"
    SUPERMARKET_GROCERY_STORE = "Supermarket/Grocery Store"
    MEDICAL_OFFICE = "Medical Office"
    SELF_STORAGE_FACILITY = "Self-Storage Facility"
    PARKING = "Parking"
    OTHER_RECREATION = "Other - Recreation"
    COLLEGE_UNIVERSITY = "College/University"
    OTHER_ENTERTAINMENT_PUBLIC_ASSEMBLY = "Other - Entertainment/Public Assembly"
    SENIOR_CARE_COMMUNITY = "Senior Care Community"
    RESIDENCE_HALL_DORMITORY = "Residence Hall/Dormitory"
    MULTIFAMILY_HOUSING = "Multifamily Housing"
    RESTAURANT = "Restaurant"
    LABORATORY = "Laboratory"
    REFRIGERATED_WAREHOUSE = "Refrigerated Warehouse"
    SOCIAL_MEETING_HALL = "Social/Meeting Hall"
    HOSPITAL_GENERAL_MEDICAL_SURGICAL = "Hospital (General Medical & Surgical)"
    MANUFACTURING_INDUSTRIAL_PLANT = "Manufacturing/Industrial Plant"
    REPAIR_SERVICES_VEHICLE_SHOE_LOCKSMITH_ETC = "Repair Services (Vehicle, Shoe, Locksmith, etc)"
    FITNESS_CENTER_HEALTH_CLUB_GYM = "Fitness Center/Health Club/Gym"
    AUTOMOBILE_DEALERSHIP = "Automobile Dealership"
    MUSEUM = "Museum"
    OTHER_LODGING_RESIDENTIAL = "Other - Lodging/Residential"
    STRIP_MALL = "Strip Mall"
    LIBRARY = "Library"
    OTHER_SPECIALTY_HOSPITAL = "Other/Specialty Hospital"
    FINANCIAL_OFFICE = "Financial Office"
    URGENT_CARE_CLINIC_OTHER_OUTPATIENT = "Urgent Care/Clinic/Other Outpatient"
    OTHER_SERVICES = "Other - Services"
    BANK_BRANCH = "Bank Branch"
    OTHER_MALL = "Other - Mall"
    DATA_CENTER = "Data Center"
    PERFORMING_ARTS = "Performing Arts"
    OTHER_EDUCATION = "Other - Education"
    PRISON_INCARCERATION = "Prison/Incarceration"
    LIFESTYLE_CENTER = "Lifestyle Center"
    OTHER_PUBLIC_SERVICES = "Other - Public Services"
    OTHER_RESTAURANT_BAR = "Other - Restaurant/Bar"
    ADULT_EDUCATION = "Adult Education"
    OTHER_UTILITY = "Other - Utility"
    POLICE_STATION = "Police Station"
    COURTHOUSE = "Courthouse"
    FIRE_STATION = "Fire Station"
    RESIDENTIAL_CARE_FACILITY = "Residential Care Facility"
    MOVIE_THEATER = "Movie Theater"
    PERSONAL_SERVICES_HEALTH_BEAUTY_DRY_CLEANING_ETC = "Personal Services (Health/Beauty, Dry Cleaning, etc)"
    PRE_SCHOOL_DAYCARE = "Pre-school/Daycare"


class BuildingUseTypeSecondLargestProperty(str, Enum):
    """Type d'usage du second bâtiment le plus grand"""

    PARKING = "Parking"
    OFFICE = "Office"
    RETAIL_STORE = "Retail Store"
    OTHER = "Other"
    NON_REFRIGERATED_WAREHOUSE = "Non-Refrigerated Warehouse"
    RESTAURANT = "Restaurant"
    FITNESS_CENTER_HEALTH_CLUB_GYM = "Fitness Center/Health Club/Gym"
    DATA_CENTER = "Data Center"
    OTHER_SERVICES = "Other - Services"
    SUPERMARKET_GROCERY_STORE = "Supermarket/Grocery Store"
    MULTIFAMILY_HOUSING = "Multifamily Housing"
    MEDICAL_OFFICE = "Medical Office"
    LABORATORY = "Laboratory"
    DISTRIBUTION_CENTER = "Distribution Center"
    BANK_BRANCH = "Bank Branch"
    OTHER_ENTERTAINMENT_PUBLIC_ASSEMBLY = "Other - Entertainment/Public Assembly"
    K_12_SCHOOL = "K-12 School"
    SWIMMING_POOL = "Swimming Pool"
    OTHER_RECREATION = "Other - Recreation"
    REPAIR_SERVICES_VEHICLE_SHOE_LOCKSMITH_ETC = "Repair Services (Vehicle, Shoe, Locksmith, etc)"
    SELF_STORAGE_FACILITY = "Self-Storage Facility"
    HOTEL = "Hotel"
    WORSHIP_FACILITY = "Worship Facility"
    OTHER_PUBLIC_SERVICES = "Other - Public Services"
    REFRIGERATED_WAREHOUSE = "Refrigerated Warehouse"
    OTHER_EDUCATION = "Other - Education"
    PERFORMING_ARTS = "Performing Arts"
    OTHER_RESTAURANT_BAR = "Other - Restaurant/Bar"
    ADULT_EDUCATION = "Adult Education"
    BAR_NIGHTCLUB = "Bar/Nightclub"
    MANUFACTURING_INDUSTRIAL_PLANT = "Manufacturing/Industrial Plant"
    FOOD_SALES = "Food Sales"
    AUTOMOBILE_DEALERSHIP = "Automobile Dealership"
    VOCATIONAL_SCHOOL = "Vocational School"
    PERSONAL_SERVICES_HEALTH_BEAUTY_DRY_CLEANING_ETC = "Personal Services (Health/Beauty, Dry Cleaning, etc)"
    COURTHOUSE = "Courthouse"
    RESIDENCE_HALL_DORMITORY = "Residence Hall/Dormitory"
    MOVIE_THEATER = "Movie Theater"
    CONVENIENCE_STORE_WITHOUT_GAS_STATION = "Convenience Store without Gas Station"
    COLLEGE_UNIVERSITY = "College/University"
    ENCLOSED_MALL = "Enclosed Mall"
    FINANCIAL_OFFICE = "Financial Office"
    OTHER_LODGING_RESIDENTIAL = "Other - Lodging/Residential"
    FOOD_SERVICE = "Food Service"
    PRE_SCHOOL_DAYCARE = "Pre-school/Daycare"
    SOCIAL_MEETING_HALL = "Social/Meeting Hall"
    HOSPITAL_GENERAL_MEDICAL_SURGICAL = "Hospital (General Medical & Surgical)"


class BuildingUseTypeThirdLargestProperty(str, Enum):
    """Type d'usage du second bâtiment le plus grand"""

    OFFICE = "Office"
    RETAIL_STORE = "Retail Store"
    PARKING = "Parking"
    OTHER = "Other"
    RESTAURANT = "Restaurant"
    NON_REFRIGERATED_WAREHOUSE = "Non-Refrigerated Warehouse"
    DATA_CENTER = "Data Center"
    MULTIFAMILY_HOUSING = "Multifamily Housing"
    SWIMMING_POOL = "Swimming Pool"
    MEDICAL_OFFICE = "Medical Office"
    SOCIAL_MEETING_HALL = "Social/Meeting Hall"
    FOOD_SERVICE = "Food Service"
    PRE_SCHOOL_DAYCARE = "Pre-school/Daycare"
    BANK_BRANCH = "Bank Branch"
    OTHER_ENTERTAINMENT_PUBLIC_ASSEMBLY = "Other - Entertainment/Public Assembly"
    FITNESS_CENTER_HEALTH_CLUB_GYM = "Fitness Center/Health Club/Gym"
    OTHER_RESTAURANT_BAR = "Other - Restaurant/Bar"
    FINANCIAL_OFFICE = "Financial Office"
    OTHER_SERVICES = "Other - Services"
    K_12_SCHOOL = "K-12 School"
    OTHER_EDUCATION = "Other - Education"
    LABORATORY = "Laboratory"
    OTHER_RECREATION = "Other - Recreation"
    SELF_STORAGE_FACILITY = "Self-Storage Facility"
    OTHER_TECHNOLOGY_SCIENCE = "Other - Technology/Science"
    REFRIGERATED_WAREHOUSE = "Refrigerated Warehouse"
    OTHER_UTILITY = "Other - Utility"
    CONVENIENCE_STORE_WITHOUT_GAS_STATION = "Convenience Store without Gas Station"
    PERSONAL_SERVICES_HEALTH_BEAUTY_DRY_CLEANING_ETC = "Personal Services (Health/Beauty, Dry Cleaning, etc)"
    BAR_NIGHTCLUB = "Bar/Nightclub"
    MANUFACTURING_INDUSTRIAL_PLANT = "Manufacturing/Industrial Plant"
    OTHER_SPECIALTY_HOSPITAL = "Other/Specialty Hospital"
    FAST_FOOD_RESTAURANT = "Fast Food Restaurant"
    WORSHIP_FACILITY = "Worship Facility"
    SUPERMARKET_GROCERY_STORE = "Supermarket/Grocery Store"
    DISTRIBUTION_CENTER = "Distribution Center"
    STRIP_MALL = "Strip Mall"


class BuildingData(BaseModel):
    YearBuilt: int = Field(
        ge=1900,
        le=datetime.datetime.now().year,
        description="Année de construction"
    )

    NumberofBuildings: int = Field(
        gt=0,
        description="Nombre de bâtiments"
    )

    NumberofFloors: int = Field(
        gt=0,
        description="Nombre d'étages"
    )

    ListOfAllPropertyUseTypes: str = Field(
        description="Liste des usages des bâtiments"
    )

    PropertyGFATotal: int = Field(
        gt=0,
        description="Surface en pieds carrés"
    )

    PrimaryPropertyType: PropertyType = Field(
        description="Usage principal"
    )

    LargestPropertyUseType: BuildingUseTypeLargestProperty = Field(
        description="Usage du plus grand bâtiment"
    )

    SecondLargestPropertyUseType: None | BuildingUseTypeSecondLargestProperty = Field(
        description="Usage du second plus grand bâtiment",
        default=None
    )

    ThirdLargestPropertyUseType: None | BuildingUseTypeThirdLargestProperty = Field(
        description="Usage du troisième plus grand bâtiment",
        default=None
    )

app = FastAPI()

with open(os.path.join("pickle", "energy_use.pkl"), 'rb') as f:
    model_energy = pickle.load(f)

with open(os.path.join("pickle", "greenhouse_gas_emission.pkl"), 'rb') as f:
    model_gas_emission = pickle.load(f)

with open(os.path.join("pickle", "binary_encoder.pkl"), 'rb') as f:
    encoder = pickle.load(f)


def construct_features(data: BuildingData):
    building = pd.DataFrame(data={
        'YearBuilt': data.YearBuilt,
        'NumberofBuildings': data.NumberofBuildings,
        'NumberofFloors': data.NumberofFloors,
        'ListOfAllPropertyUseTypes': data.ListOfAllPropertyUseTypes,
        'PropertyGFATotal': data.PropertyGFATotal,
        'PrimaryPropertyType': data.PrimaryPropertyType,
        'LargestPropertyUseType': data.LargestPropertyUseType,
        'SecondLargestPropertyUseType': data.SecondLargestPropertyUseType,
        'ThirdLargestPropertyUseType': data.ThirdLargestPropertyUseType
    }, index=[0])

    building_encoded_value = encoder.transform(
        building[['PrimaryPropertyType', 'LargestPropertyUseType', 'SecondLargestPropertyUseType', 'ThirdLargestPropertyUseType']]
    )

    building = pd.concat([building, building_encoded_value], axis=1)

    building['BuildingAge'] = 2026 - building['YearBuilt']
    building['NumberofUseTypes'] = building['ListOfAllPropertyUseTypes'].str.split(',').apply(len)
    building['GFAbyFloor'] = building['PropertyGFATotal'] / building['NumberofFloors']

    features = building[[
        'BuildingAge', 'NumberofBuildings', 'NumberofFloors', 'NumberofUseTypes', 'PropertyGFATotal','LargestPropertyUseType_0',
        'LargestPropertyUseType_1', 'LargestPropertyUseType_2', 'LargestPropertyUseType_3', 'LargestPropertyUseType_4',
        'LargestPropertyUseType_5', 'SecondLargestPropertyUseType_0', 'SecondLargestPropertyUseType_1',
        'SecondLargestPropertyUseType_2', 'SecondLargestPropertyUseType_3', 'SecondLargestPropertyUseType_4',
        'SecondLargestPropertyUseType_5', 'ThirdLargestPropertyUseType_0', 'ThirdLargestPropertyUseType_1',
        'ThirdLargestPropertyUseType_2', 'ThirdLargestPropertyUseType_3', 'ThirdLargestPropertyUseType_4',
        'ThirdLargestPropertyUseType_5', 'GFAbyFloor'
    ]]

    return features


@app.post("/predict/energy")
def predict_energy_use(data: BuildingData):
    prediction = model_energy.predict(construct_features(data))
    return prediction[0]


@app.post("/predict/emission")
def predict_greenhouse_gas_emission(data: BuildingData):
    prediction = model_gas_emission.predict(construct_features(data))
    return prediction[0]
