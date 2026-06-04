ALL_COURTS = {
    "5v5-A",
    "5v5-B",
    "5v5-C",
    "7v7-A",
    "7v7-B"
}

OVERLAP_MAP = {
    "5v5-A": ["7v7-A"],
    "5v5-B": ["7v7-A", "7v7-B"],
    "5v5-C": ["7v7-B"],

    "7v7-A": ["5v5-A", "5v5-B"],
    "7v7-B": ["5v5-B", "5v5-C"]
}


def calculate_availability(booked_courts):
    blocked = set()

    for court in booked_courts:
        blocked.update(OVERLAP_MAP.get(court, []))

    unavailable = set(booked_courts) | blocked
    available = ALL_COURTS - unavailable

    return {
        "booked": list(booked_courts),
        "blocked": list(blocked),
        "available": list(available)
    }