# app/domain/insurance_service.py
from app.domain.models import CallerProfile
from app.core.constants import PolicyTiers

class InsuranceService:
    @staticmethod
    def evaluate_policy(profile: CallerProfile) -> str:
        """
        Determines the correct motor insurance policy based on user input.
        """
        # If they need zero-depreciation or drive heavily, they get comprehensive
        if profile.needs_zero_depreciation or (profile.annual_mileage and "high" in profile.annual_mileage.lower()):
            return PolicyTiers.COMPREHENSIVE.value
        
        # Default for older cars or low mileage
        return PolicyTiers.THIRD_PARTY.value