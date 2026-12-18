import math


def calculate_fare(distance_km: float, waiting_minutes: int = 0) -> int:
    if distance_km < 0:
        raise ValueError("distance_km cannot be negative")
    if waiting_minutes < 0:
        raise ValueError("waiting_minutes cannot be negative")

    extra_distance = max(0, distance_km - 1.5)
    return 25 + math.ceil(extra_distance * 13) + waiting_minutes


def night_fare(distance_km: float, start_hour: int) -> int:
    if not 0 <= start_hour <= 23:
        raise ValueError("start_hour must be between 0 and 23")

    fare = calculate_fare(distance_km)
    if start_hour < 5 or start_hour >= 22:
        return math.ceil(fare * 1.25)
    return fare
