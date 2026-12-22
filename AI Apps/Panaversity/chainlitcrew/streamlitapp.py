import streamlit as st
import json
from crewai import Crew
from pydantic import BaseModel
from crewagents import run

@st.cache_data
def generate_response(tour_place, tour_budget, Hotel_budget, Duration):
    # run this function from cache if exists otherwise it will run the "run" from crewagent.py file
    return run(tour_place, tour_budget, Hotel_budget, Duration)

# Streamlit UI
st.title("🌍 Travel Assistant")
st.write("Plan your trip to any city by searching for best hotels, restaurants, and tourist spot details.")
st.write("Enter your tour destinatiion, your tour budget, hotel budget and duration of your tour and let us do the rest!")

# User Inputs 
tour_place = st.text_input("Enter your destination:")
tour_budget =  st.number_input("Enter your tourism budget in Dollars:", min_value=0.0, step=25.0)
Hotel_budget = st.number_input("Enter your Hotel budget in Dollars:", min_value=0.0, step=25.0)
Duration = st.number_input("Enter duration (days):", min_value=1, step=1)


if tour_place and tour_budget and Hotel_budget and Duration:
    if st.button("Plan my tour"):
        with st.spinner("Generating your travel itinerary..."):
            st.write("Sit tight! We will get back with all the details you need to get your tour planned")
            final_trip_plan = generate_response(tour_place, tour_budget, Hotel_budget, Duration)
            
            if isinstance(final_trip_plan, BaseModel):
                final_trip_plan = final_trip_plan.model_dump()

            st.write("Generated Trip Plan:")
            raw_json = final_trip_plan.get("raw", "")

            if raw_json.startswith("```json"):
                raw_json = raw_json[7:]  # Remove starting ```json
            if raw_json.endswith("```"):
                raw_json = raw_json[:-3]  # Remove ending ```

            try:
                parsed_data = json.loads(raw_json)
                final_trip_plan = parsed_data  # Replace with properly structured data
            except json.JSONDecodeError:
                st.error("Error parsing JSON data")

            if final_trip_plan:
                # Display Hotels
                st.header("🏨 Hotels")
                hotels = final_trip_plan.get("hotels", {})

                # Debugging: Print hotel data
                # st.write("Hotels Data:", hotels)

                # Ensure data exists before looping
                if "hotels_list" in hotels and "address" in hotels and "prices_list" in hotels:
                    for i in range(len(hotels["hotels_list"])):
                        st.subheader(hotels["hotels_list"][i])
                        st.text(f"📍 {hotels['address'][i]}")
                        st.text(f"💰 {hotels['prices_list'][i]}")
                else:
                    st.error("Hotel data is missing or improperly formatted.")

                
                st.markdown("---")

                # Display Tourist Spots
                st.header("🎡 Tourist Spots")
                tourism = final_trip_plan.get("tourism_spots", {})
                for i in range(len(tourism.get("tourism_spots_list", []))):
                    st.subheader(tourism["tourism_spots_list"][i])
                    st.text(f"📌 {tourism['address'][i]}")
                    st.text(f"🎟️ {tourism['prices'][i]}")

                st.markdown("---")

                # Display Restaurants
                st.header("🍽 Restaurants")
                restaurants = final_trip_plan.get("restaurants", {})
                for i in range(len(restaurants.get("rest_list", []))):
                    st.subheader(restaurants["rest_list"][i])
                    st.text(f"📌 {restaurants['address'][i]}")
                    review = restaurants["reviews"].get(restaurants["rest_list"][i], "No review available")
                    st.text(f"⭐ {review}")
            else:
                st.error("No trip plan generated. Please try again.")