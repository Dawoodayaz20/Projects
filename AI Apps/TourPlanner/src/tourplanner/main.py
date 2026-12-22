import sys
import warnings
from datetime import datetime
from crewai.flow.flow import Flow, start, listen, router
from litellm import completion
from dotenv import load_dotenv
import os
# from maps_utils import get_coordinates, get_route


load_dotenv()  # Load environment variables from .env
Aimodel = os.getenv("GEMINI_MODEL")  # Access the model
api_key = os.getenv("GEMINI_API_KEY")  # Access the API key

class AiTour(Flow):
    model = Aimodel
    print("Hello Sir! This is your Tour Guide. I will help you to plan your tour.")
    home : str = "Islamabad Pakistan"
    destination = input("So which place are you planning to visit: ")
    budget = int(input("How much budget do you have in dollars for this tour: "))
    fuelperlitre = "$10"
    
    @start()
    def tourDist(self):
        response = completion(
            model = self.model,
            messages=[
                {
                    "role" : "user",
                    "content" : f"Calculate the distance between my home {self.home} and {self.destination} and response with the distance in km."
                }
                ]
        )
        self.distance = response["choices"][0]["message"]["content"].strip()
        print(f"So it will take you {self.distance} km to reach your destination.")
        return self.distance
    

    @listen(tourDist)
    def TourismPlaces(self):
        response = completion(
            model=self.model,
            messages=[{"role": "user", "content": f"Make a list of 5 most interesting places to visit in {self.destination} that reflects their culture and history. Give me the names of those places."}]
        )
        touristPlaces = response["choices"][0]["message"]["content"].strip()
        print("City Tour Guide:")
        return touristPlaces

    @listen(TourismPlaces)
    def tourPlanning(self, distance):
        print("Now let's plan your trip.")
        response = completion(
            model = self.model,
            messages=[
                {
                    "role" : "user",
                    "content" : f"From the list {touristPlaces} of places. Make a tour plan to {self.place} from {self.home} with a budget of {self.budget}."
                }
                ]
        )
        tourplan = response["choices"][0]["message"]["content"].strip()
        print(tourplan)

    @listen(tourPlanning)
    def tourFuel(self):
        response = completion(
            model = self.model,
            messages=[
                {
                    "role" : "user",
                    "content" : f"Calculate the fuel cost for the trip from {self.home} to {self.destination} and return the cost."
                }
                ]
        )
        fuelCost = response["choices"][0]["message"]["content"].strip()
        print(f"The fuel cost for the trip will be {fuelCost}.")
        return fuelCost

def kickoff():
    flow = AiTour()
    print("Final Output:")
    flow.kickoff()

if __name__ == "__main__":
    flow = AiTour()
    final_output = flow.kickoff()
    print("Final Output:")
    print(final_output)