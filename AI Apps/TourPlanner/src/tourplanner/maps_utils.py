# # maps_utils.py
# import requests

# def get_coordinates(place):
#     url = f"https://nominatim.openstreetmap.org/search?q={place}&countrycodes=PK&format=json"
#     headers = {"User-Agent": "Mozilla/5.0"}
#     response = requests.get(url, headers=headers)

#     if response.status_code == 200 and response.text.strip():
#         data = response.json()
#         if data:
#             return float(data[0]["lat"]), float(data[0]["lon"])
#     return None

# def get_route(start_coords, end_coords):
#     url = f"http://router.project-osrm.org/route/v1/driving/{start_coords[1]},{start_coords[0]};{end_coords[1]},{end_coords[0]}?overview=false"
#     response = requests.get(url).json()

#     if "routes" in response and response["routes"]:
#         return int(response["routes"][0]["distance"] / 1000)  # Convert to km
#     return None

import requests

def get_coordinates_pakistan(place):
    url = f"https://nominatim.openstreetmap.org/search?q={place}&countrycodes=PK&format=json"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    if response.status_code == 200 and response.text.strip():
        data = response.json()
        if data:
            return float(data[0]["lat"]), float(data[0]["lon"])
    return None

def get_route(start_coords, end_coords):
    url = f"http://router.project-osrm.org/route/v1/driving/{start_coords[1]},{start_coords[0]};{end_coords[1]},{end_coords[0]}?overview=false&steps=true"
    response = requests.get(url).json()

    if "routes" in response and response["routes"]:
        distance = int(response["routes"][0]["distance"] / 1000)  # Convert to km
        steps = response["routes"][0]["legs"][0]["steps"]  # Extract directions
        
        directions = [step["maneuver"]["instruction"] for step in steps]  # Get instructions
        return distance, directions
    return None, None
