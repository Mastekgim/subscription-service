from enum import Enum

class PlanType(str, Enum):
    basic = "Basic"
    standard = "Standard"
    premium = "Premium"
