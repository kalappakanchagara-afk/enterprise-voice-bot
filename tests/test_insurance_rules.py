# tests/test_insurance_rules.py
from app.domain.insurance_service import InsuranceService
from app.domain.models import CallerProfile
from app.core.constants import PolicyTiers

def test_comprehensive_policy_evaluation():
    profile = CallerProfile(needs_zero_depreciation=True)
    assert InsuranceService.evaluate_policy(profile) == PolicyTiers.COMPREHENSIVE.value

def test_third_party_policy_evaluation():
    profile = CallerProfile(needs_zero_depreciation=False)
    assert InsuranceService.evaluate_policy(profile) == PolicyTiers.THIRD_PARTY.value