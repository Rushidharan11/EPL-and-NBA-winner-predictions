import json
import requests
import numpy as np
import streamlit as st
from streamlit_lottie import st_lottie
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

st.title("Premier League")

# Lottie files
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

def load_lottiefile(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)

# Load Assets
lottie_coding1 = load_lottieurl("https://assets7.lottiefiles.com/packages/lf20_yLCHY6q3aU.json")
lottie_coding2 = load_lottiefile("Pages/versus.json")

with st.container():
    st_lottie(lottie_coding1, height=300, key="coding1")
    st.write("The Premier League (legal name: The Football Association Premier League Limited) is the highest level of the English football league system. Contested by 20 clubs, it operates on a system of promotion and relegation with the English Football League (EFL). Seasons typically run from August to May with each team playing 38 matches against all other teams both home and away. Most games are played on Saturday and Sunday afternoons, with occasional weekday evening fixtures. The competition was founded as the FA Premier League on 20 February 1992 following the decision of First Division (top-tier league from 1888 until 1992) clubs to break away from the English Football League. However, teams may still be relegated into and promoted from the EFL Championship. The Premier League takes advantage of a lucrative television rights sale to Sky: from 2019 to 2020, accumulated television rights were worth around £3.1 billion a year, with Sky and BT Group securing the domestic rights to broadcast 128 and 32 games respectively.")

# Create a dropdown box
selected_option = st.selectbox("Select a Team 1", ["Arsenal", "Aston Villa", "Brentford", "Brighton Hove Albion", "Burnley",
                                                    "Chelsea", "Crystal Palace", "Everton", "Leeds", "Leeds United", "Leicester",
                                                    "Leicester City", "Liverpool", "Manchester City", "Manchester United", "Newcastle United",
                                                    "Norwich City", "Southampton", "Spurs", "Tottenham Hotspur", "Watford", "West Ham United",
                                                    "Wolves", "Wolverhampton Wanderers"])

# Display the selected option
st.write("You selected:", selected_option)

# Styling by CSS
st.markdown(
    """
    <style>
    .lottie-container {
        display: flex;
        justify-content: center;
        align-items: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Display the Lottie animation
st.markdown("<div class='lottie-container'>", unsafe_allow_html=True)
st_lottie(lottie_coding2, height=200)
st.markdown("</div>", unsafe_allow_html=True)

# Create a dropdown box
selected_option = st.selectbox("Select a Team 2", ["Arsenal", "Aston Villa", "Brentford", "Brighton Hove Albion", "Burnley",
                                                    "Chelsea", "Crystal Palace", "Everton", "Leeds", "Leeds United", "Leicester",
                                                    "Leicester City", "Liverpool", "Manchester City", "Manchester United", "Newcastle United",
                                                    "Norwich City", "Southampton", "Spurs", "Tottenham Hotspur", "Watford", "West Ham United",
                                                    "Wolves", "Wolverhampton Wanderers"])

# Display the selected option
st.write("You selected:", selected_option)

# Step 1: Load the dataset
data = pd.read_csv('EPLData.csv')

# Extract features and target variable
X = data.drop('Rk', axis=1)
y = data['Rk']

# Step 2: Preprocess the data
le = LabelEncoder()
X_encoded = X.apply(le.fit_transform)
y_encoded = le.fit_transform(y)  # Encode the target variable

# Step 3: Load the trained model
model = RandomForestClassifier()  # Example: Random Forest Classifier
model.fit(X_encoded, y_encoded)  # Fit the model with the dataset

# Step 4: Create a Streamlit app
st.title('Machine Learning App')

# Step 5: Define user inputs
input_data = selected_option  # Use the selected option as the input

# Step 6: Preprocess the input data
input_encoded = le.transform([input_data])

# Step 7: Make predictions using the trained model
prediction = model.predict(input_encoded.reshape(1, -1))

# Step 8: Decode the predicted label
predicted_team = le.inverse_transform(prediction)

# Step 9: Display the prediction
st.write('Prediction:', predicted_team[0])
