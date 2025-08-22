import streamlit as st
import pandas as pd

# Sample dataset

data = {
    "Food": ["Pizza", "Burger", "Pasta", "Salad", "Biryani", "Sushi", "Dosa", "Paneer Tikka", "Ice Cream", "Chocolate Cake"],
    "Category": ["Fast Food", "Fast Food", "Italian", "Healthy", "Indian", "Japanese", "Indian", "Indian", "Dessert", "Dessert"],
    "Taste": ["Savory", "Savory", "Savory", "Fresh", "Spicy", "Savory", "Savory", "Spicy", "Sweet", "Sweet"]
}

df = pd.DataFrame(data)


# Streamlit UI

st.set_page_config(page_title="🍴 Food Recommendation System", layout="centered")

st.title("🍴 Food Recommendation System")
st.write("Get food suggestions based on your mood and preferences!")

# User input
mood = st.selectbox("How are you feeling today?", ["Hungry", "Happy", "Sad", "Tired", "Excited"])
category = st.multiselect("Select your preferred food category:", df["Category"].unique())
taste = st.radio("What taste do you prefer?", ["Any", "Savory", "Sweet", "Spicy", "Fresh"])

# Recommendation logic

recommendations = df.copy()

if category:
    recommendations = recommendations[recommendations["Category"].isin(category)]

if taste != "Any":
    recommendations = recommendations[recommendations["Taste"] == taste]

# Mood-based suggestion boost

if mood == "Sad":
    recommendations = recommendations[recommendations["Taste"].isin(["Sweet", "Spicy"])]
elif mood == "Tired":
    recommendations = recommendations[recommendations["Taste"].isin(["Savory", "Fresh"])]
elif mood == "Excited":
    recommendations = recommendations[recommendations["Taste"].isin(["Spicy", "Savory"])]

# Display recommendations

st.subheader("✨ Recommended Foods for You:")

if not recommendations.empty:
    for food in recommendations["Food"].unique():
        st.success(f"🍽️ {food}")
else:
    st.warning("No matching food found. Try changing your preferences!")

# Footer

st.write("---")
st.caption("Made with ❤️ using Streamlit")
