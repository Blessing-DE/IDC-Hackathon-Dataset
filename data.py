# importing libraries
import random
from datetime import datetime
import pandas as pd
from faker import Faker
from tqdm import tqdm

# Initialize Faker and progress bar
fake = Faker()
tqdm.pandas()

# Constants
NUM_ROWS = 700_800
START_YEAR = 2015
END_YEAR = 2025

# Nigerian states and international countries
NIGERIAN_STATES = [
    "Lagos", "Kano", "Kaduna", "Rivers", "Oyo", "Enugu", "Benue", "Delta",
    "Abia", "Plateau", "Cross River", "Edo", "Imo", "Borno", "Niger", "Sokoto",
    "Bayelsa", "Ekiti", "Osun", "Kwara", "Taraba", "Adamawa", "Zamfara", "Gombe",
    "Yobe", "Kebbi", "Jigawa", "Anambra", "Ebonyi", "FCT"
]

INTERNATIONAL_COUNTRIES = [
    "USA", "UK", "Germany", "Canada", "South Africa", "China", "France", "Brazil", "India", "Australia"
]


AKWA_IBOM_CITIES = ["Uyo", "Eket", "Ikot Ekpene", "Oron", "Abak", "Ikot Abasi", "Itu", "Ibeno"]

TOURISM_TYPES = ["Domestic", "International"]
ACCOMMODATION_TYPES = ["Hotel", "Guesthouse", "Airbnb", "Resort", "Hostel"]
VISIT_PURPOSES = ["Leisure", "Business", "Religious", "Cultural", "Education"]
SATISFACTION_LEVELS = ["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"]
TRANSPORT_MODES = ["Car", "Bus", "Flight", "Boat", "Train"]
COMPANIONS = ["Solo", "Family", "Friends", "Tour Group"]
AGE_GROUPS = ["18-25", "26-35", "36-50", "51+"]
GENDERS = ["Male", "Female", "Other"]
CURRENCIES = ["USD", "EUR", "GBP", "CAD", "CNY", "ZAR"]

EXCITING_PARTS = [
    "Local cuisine", "Beach experience", "Cultural festivals", "Hospitality", "Nightlife", "Scenery"
]

ANNOYING_PARTS = [
    "Traffic", "Power outages", "Poor signage", "Mosquitoes", "Limited Wi-Fi", "High prices"
]

RECOMMENDATIONS = ["Yes", "No", "Maybe"]

# Function to generate one row of data
def generate_row():
    year = random.randint(START_YEAR, END_YEAR)
    is_international = random.random() < 0.15  # 15% international visitors

    state_of_origin = random.choice(INTERNATIONAL_COUNTRIES) if is_international else random.choice(NIGERIAN_STATES)
    currency = random.choice(CURRENCIES) if is_international else "NGN"
    tourist_type = "International" if is_international else "Domestic"

    city = random.choice(AKWA_IBOM_CITIES)
    accommodation = random.choice(ACCOMMODATION_TYPES)
    nights = random.randint(1, 14)
    spending = round(random.uniform(100, 5000), 2)

    start_date = datetime(year, 1, 1).date()
    end_date = datetime(year, 12, 31).date()
    date_of_visit = fake.date_between(start_date=start_date, end_date=end_date)

    satisfaction = random.choice(SATISFACTION_LEVELS)
    transport = random.choice(TRANSPORT_MODES)
    companions = random.choice(COMPANIONS)
    age_group = random.choice(AGE_GROUPS)
    gender = random.choice(GENDERS)
    exciting = random.choice(EXCITING_PARTS)
    annoying = random.choice(ANNOYING_PARTS)
    cultural_rating = random.randint(1, 5)
    food_rating = random.randint(1, 5)
    cleanliness_rating = random.randint(1, 5)
    recommend = random.choice(RECOMMENDATIONS)

    # Introduce noise
    if random.random() < 0.01:
        satisfaction = None
    if random.random() < 0.01:
        city = city.lower()
    if random.random() < 0.005:
        accommodation = "H0tel"
    if random.random() < 0.005:
        accommodation = "gesthouse"
    if random.random() < 0.01:
        gender = None
    if random.random() < 0.01:
        food_rating = None

    return {
        "Year": year,
        "DateOfVisit": date_of_visit,
        "IsInternational": is_international,
        "StateOfOrigin": state_of_origin,
        "CurrencyUsed": currency,
        "SpendingUSD": spending,
        "City": city,
        "AccommodationType": accommodation,
        "NightsStayed": nights,
        "TouristType": tourist_type,
        "VisitPurpose": random.choice(VISIT_PURPOSES),
        "SatisfactionLevel": satisfaction,
        "TransportationMode": transport,
        "TravelCompanions": companions,
        "AgeGroup": age_group,
        "Gender": gender,
        "MostExcitingPart": exciting,
        "MostAnnoyingPart": annoying,
        "CulturalExperienceRating": cultural_rating,
        "FoodExperienceRating": food_rating,
        "CleanlinessRating": cleanliness_rating,
        "WouldRecommend": recommend
    }


    # Generate dataset
print("Generating dataset...")
data = [generate_row() for _ in tqdm(range(NUM_ROWS))]

# Convert to DataFrame
df = pd.DataFrame(data)

# Optional: Save to CSV
df.to_csv("akwa_ibom_tourism_data.csv", index=False)

print("Dataset generation complete!")
