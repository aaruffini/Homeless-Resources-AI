from geopy.geocoders import Nominatim

if __name__ == '__main__':
    geolocator = Nominatim(user_agent="igme384_final_project")

    with open("../addresses.txt", "r", encoding="utf-8") as file:  # w to override, a to append

        # super long delay on this... will work and then error for 20 min until it works randomly again
        for address in file:
            geocoded_address = geolocator.geocode(address)
            if geocoded_address:
                print("___________________________________")
                print(address)
                print("Latitude:", geocoded_address.latitude)
                print("Longitude:", geocoded_address.longitude)
                print("_____________________________")
            else:
                print("Address not found.")