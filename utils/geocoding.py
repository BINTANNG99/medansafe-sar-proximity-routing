from geopy.exc import GeocoderServiceError, GeocoderTimedOut
from geopy.extra.rate_limiter import RateLimiter
from geopy.geocoders import Nominatim

USER_AGENT = "medansafe-flood-aware-routing/1.0"
_geolocator = Nominatim(user_agent=USER_AGENT, timeout=10)
_geocode = RateLimiter(_geolocator.geocode, min_delay_seconds=1.0, swallow_exceptions=False)


def geocode_address(address: str):
    """Geocode a user-entered location with explicit Medan context."""
    query = f"{address}, Medan, Sumatera Utara, Indonesia"
    try:
        location = _geocode(query, exactly_one=True, country_codes="id")
    except (GeocoderTimedOut, GeocoderServiceError):
        return None, None, None

    if not location:
        return None, None, None
    return float(location.latitude), float(location.longitude), str(location.address)


def is_within_graph_bounds(lat: float, lon: float, G, margin_deg: float = 0.005) -> bool:
    """Check against the downloaded graph bounding box, not an admin-boundary polygon."""
    xs = [float(data["x"]) for _, data in G.nodes(data=True)]
    ys = [float(data["y"]) for _, data in G.nodes(data=True)]
    return (
        min(ys) - margin_deg <= lat <= max(ys) + margin_deg
        and min(xs) - margin_deg <= lon <= max(xs) + margin_deg
    )
