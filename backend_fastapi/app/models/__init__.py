"""
Database models
"""
from app.models.pilgrim import Pilgrim
from app.models.agency import Agency
from app.models.tent import Tent
from app.models.hotel import Hotel
from app.models.heat_alert import HeatAlert
from app.models.crowd_zone import CrowdZone

__all__ = ["Pilgrim", "Agency", "Tent", "Hotel", "HeatAlert", "CrowdZone"]

