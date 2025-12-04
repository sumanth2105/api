from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import (
    Aadhar,
    UidaiProfile,
    ElectricitySummary,
    TelecomSummary,
    GasSummary,
    BankingSummary,
)



@require_GET
def profile_by_phone(request, phone_number):
    """
    Given a phone number, return combined data from:
    - UidaiProfile
    - ElectricitySummary
    - TelecomSummary
    - GasSummary
    - BankingSummary
    """
    data = {"phone_number": phone_number}

    try:
        a = Aadhar.objects.get(phone_number=phone_number)
        data["aadhar_profile"] = {
            "aadhar_number": a.aadhar_number,
            "full_name": a.full_name,
            "gender": a.gender,
            "date_of_birth": a.date_of_birth.isoformat(),
            "address": a.address,
            "pincode": a.pincode,
            "phone_number": a.phone_number,
            "email": a.email,
        }
    except Aadhar.DoesNotExist:
        data["aadhar_profile"] = None



    try:
        uidai = UidaiProfile.objects.get(phone_number=phone_number)
        data["uidai_profile"] = {
            "aadhar_number": uidai.aadhar_number,
            "pan_number": uidai.pan_number,
            "full_name": uidai.name,
            "number_of_accounts": uidai.number_of_accounts,
            "bank_details": uidai.bank_details,
            "annual_income": float(uidai.annual_income) if uidai.annual_income is not None else None,
            "property_value": float(uidai.property_value) if uidai.property_value is not None else None,
        }
    except UidaiProfile.DoesNotExist:
        data["uidai_profile"] = None

    # Electricity (can have multiple rows)
    electricity_qs = ElectricitySummary.objects.filter(phone_number=phone_number)
    data["electricity"] = [
        {
            "full_name": e.name,
            "bill_number": e.bill_number,
            "last_month_bill": float(e.last_month_bill) if e.last_month_bill is not None else None,
            "second_last_month_bill": float(e.second_last_month_bill) if e.second_last_month_bill is not None else None,
            "third_last_month_bill": float(e.third_last_month_bill) if e.third_last_month_bill is not None else None,
            "payment_history": e.payment_history,
            "avg_bill_last_12_months": float(e.avg_bill_last_12_months) if e.avg_bill_last_12_months is not None else None,
        }
        for e in electricity_qs
    ]

    # Telecom (at most one row since phone_number is unique)
    try:
        telecom = TelecomSummary.objects.get(phone_number=phone_number)
        data["telecom"] = {
            "full_name": telecom.name,
            "last_month_bill": float(telecom.last_month_bill) if telecom.last_month_bill is not None else None,
            "second_last_month_bill": float(telecom.second_last_month_bill) if telecom.second_last_month_bill is not None else None,
            "third_last_month_bill": float(telecom.third_last_month_bill) if telecom.third_last_month_bill is not None else None,
            "avg_bill_last_12_months": float(telecom.avg_bill_last_12_months) if telecom.avg_bill_last_12_months is not None else None,
        }
    except TelecomSummary.DoesNotExist:
        data["telecom"] = None

    # Gas (may be multiple rows)
    gas_qs = GasSummary.objects.filter(phone_number=phone_number)
    data["gas"] = [
        {
            "full_name": g.name,
            "frequency": g.frequency,
            "last_bill_amount": float(g.last_bill_amount) if g.last_bill_amount is not None else None,
            "avg_bill_last_3_months": float(g.avg_bill_last_3_months) if g.avg_bill_last_3_months is not None else None,
        }
        for g in gas_qs
    ]

    # Banking (at most one row)
    try:
        bank = BankingSummary.objects.get(phone_number=phone_number)
        data["banking"] = {
            "full_name": bank.name,
            "avg_balance": float(bank.avg_balance) if bank.avg_balance is not None else None,
            "number_of_loans": bank.number_of_loans,
            "total_emi_per_month": float(bank.total_emi_per_month) if bank.total_emi_per_month is not None else None,
            "number_of_due_delays": bank.number_of_due_delays,
            "cash_inflow": float(bank.cash_inflow) if bank.cash_inflow is not None else None,
            "cash_outflow": float(bank.cash_outflow) if bank.cash_outflow is not None else None,
        }
    except BankingSummary.DoesNotExist:
        data["banking"] = None

    return JsonResponse(data)
