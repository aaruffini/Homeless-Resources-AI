from geopy.geocoders import Nominatim

if __name__ == '__main__':
    address = input("Please enter address: ")
    # Use a specific user_agent so Nominatim doesn't block requests
    geolocator = Nominatim(user_agent="igme384_final_project")
    geocoded_address = geolocator.geocode(address)

    if geocoded_address:
        print("Latitude:", geocoded_address.latitude)
        print("Longitude:", geocoded_address.longitude)
    else:
        print("Address not found. Try removing apartment/unit numbers (like #1834).")