import time
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut

geolocator = Nominatim(user_agent="medansafe-mindbyte")


def geocode_address(alamat):
    query = f"{alamat}, Medan, Sumatera Utara, Indonesia"
    try:
        location = geolocator.geocode(query, timeout=10)
        if location:
            return location.latitude, location.longitude, location.address
        return None, None, None
    except GeocoderTimedOut:
        return None, None, None


def is_within_medan(lat, lon):
    #batas wilayah Medan berdasarkan graph OSMnx
    return (3.488 <= lat <= 3.787) and (98.594 <= lon <= 98.746)