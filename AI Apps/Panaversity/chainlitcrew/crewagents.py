from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from datetime import datetime
import streamlit as st
import asyncio
import json
import os

load_dotenv()  

MODEL = os.getenv("MODEL")
Serper_api = os.getenv("SERPER_API_KEY")

SearchTool = SerperDevTool()

class HotelClass(BaseModel):
    hotels_list: list[str] = Field(..., description="list of hotels for stay")
    address: list[str] = Field(..., description="address of hotels")
    prices_list: list[str] = Field(..., description="list of hotel's prices")
    
class TourismClass(BaseModel):
    tourism_spots_list: list[str] = Field(..., description="list of 5 tourist Spots")
    address: list[str] = Field(..., description="Address of tourist spots")
    prices: list[str] = Field(..., description="Their fees for entry") 

class RestaurantClass(BaseModel):
    rest_list: list[str] = Field(..., description="list of restaurants")
    address: list[str] = Field(..., description="address of restaurants")
    reviews: dict[str, str] = Field(..., description="customer's reviews about restaurants")


# Final Trip Plan Layout:
class FinalTripPlan(BaseModel):
    hotels: HotelClass
    tourism_spots: TourismClass
    restaurants: RestaurantClass

def run(tour_place, tour_budget, Hotel_budget, Duration):

    hotel_finder = Agent(
    role='Hotel finder',
    goal=f'You will search for hotels in {tour_place} and their costs and return a list of hotels with prices.',
    backstory=f'You are an expert in hotel searches in {tour_place}, finding budget-friendly options.',
    tools=[SearchTool],
    verbose=False
    )

    tourSpot_finder = Agent(
        role='Tourism Spots Finder',
        goal=f'You will search for 5 best Tourism Spots in {tour_place} under the price range of {tour_budget}.',
        backstory='You are an experienced budget-conscious tourism expert.',
        tools=[SearchTool],
        verbose=False
    )

    Restaurant_finder = Agent(
        role='Best Restaurant Finder',
        goal=f'Find the best restaurants with delicious tastes in {tour_place}, gather the reviews of customers, their address, and their menus',
        backstory='You are very efficient in finding tourist spots.',
        tools=[SearchTool],
        verbose=False
    )
    # Manager Agent
    manager_agent = Agent(
        role="Tour Manager",
        goal=f"Oversee all agents for planning a trip to {tour_place}. Compile and structure the final itinerary.",
        backstory="A professional travel planner managing a team of specialists.",
        tools=[],
        verbose=True
    )

    # Assigning tasks to agents. 
    hotel_finding = Task(
        description=f"Find at least 5 hotels in {tour_place} within a budget of {Hotel_budget} per night. \
                    Include hotel names, addresses, and price per night. Prefer reliable sources like Booking.com, Expedia, or Google Hotels.",
        expected_output="List of 5 hotels with addresses and price per night.",
        output_pydantic=HotelClass,
        agent=hotel_finder
    )

    tourSpot_finding = Task(
        description=f'Find tourism spots in {tour_place}.',
        expected_output=f'Find 5 best tourist spots in {tour_place}, within the budget of {tour_budget}.',
        output_pydantic=TourismClass,
        agent=tourSpot_finder
    )

    Restaurant_finding = Task(
        description=f'Find best restaurants with delicious tastes in {tour_place}.',
        expected_output=f'Find the best restaurants with delicious tastes in {tour_place}, gather the reviews of customers, their address, and their menus',
        output_pydantic=RestaurantClass,
        agent=Restaurant_finder
    )

    manager_task = Task(
    description="Collect all results from agents and compile a structured travel itinerary.",
    expected_output="A complete travel itinerary including hotels, tourist spots, restaurants, and budget details.",
    output_pydantic=FinalTripPlan,
    agent=manager_agent
    )

    crew = Crew(
        agents=[hotel_finder, tourSpot_finder, Restaurant_finder, manager_agent],
        tasks=[hotel_finding, tourSpot_finding, Restaurant_finding, manager_task],
        verbose=True,
        process=Process.sequential,
        planning=True,  # Enable planning feature
        planning_llm=MODEL
    )

    final_trip_plan = crew.kickoff()  # The manager compiles and returns the trip plan
    return final_trip_plan  # Convert to dictionary