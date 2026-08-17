# app/core/constants.py
from enum import Enum

class SupportedLanguages(str, Enum):
    ENGLISH = "English"
    HINDI = "Hindi"
    MARATHI = "Marathi"
    TAMIL = "Tamil"
    KANNADA = "Kannada"

class PolicyTiers(str, Enum):
    COMPREHENSIVE = "Comprehensive Shield Plan"
    THIRD_PARTY = "Third-Party Liability Plan"