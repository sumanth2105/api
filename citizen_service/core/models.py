
from django.db import models

class Aadhar(models.Model):
    aadhar_number = models.CharField(max_length=12, unique=True)
    full_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=10, choices=[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other')
    ], null=True, blank=True)
    date_of_birth = models.DateField()
    address = models.TextField()
    pincode = models.CharField(max_length=6)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)


    class Meta:
        db_table = "uidai_aadhar"
        verbose_name = "Aadhar Record"
        verbose_name_plural = "Aadhar Records"

    def __str__(self):
        return f"{self.full_name} ({self.aadhar_number})"



class UidaiProfile(models.Model):
    aadhar_number = models.CharField(max_length=12,blank=True, null=True)
    pan_number = models.CharField(max_length=10, null=True, blank=True)
    phone_number = models.CharField(max_length=15, unique=True)
    name = models.CharField(max_length=150)

    number_of_accounts = models.IntegerField(default=0)
    bank_details = models.TextField(
        blank=True,
        help_text="Summary of bank names / account types linked to this holder",
    )

    annual_income = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Estimated annual income in INR",
    )
    property_value = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Approx total value of properties in INR",
    )

    class Meta:
        db_table = "uidai_profile"

    def __str__(self):
        return f"{self.name} ({self.phone_number})"





class ElectricitySummary(models.Model):
    phone_number = models.CharField(max_length=15)
    name = models.CharField(max_length=150)
    bill_number = models.CharField(max_length=30)  # consumer / service number

    # last 3 months’ bill amounts (you can decide order: most recent first)
    last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    second_last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    third_last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # could be JSON text / description: "2025-09: paid on time; 2025-10: late by 5 days; ..."
    payment_history = models.TextField(
        blank=True,
        help_text="Text or JSON summary of payment history",
    )

    avg_bill_last_12_months = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )



    class Meta:
        db_table = "electricity_summary"

    def __str__(self):
        return f"{self.bill_number} ({self.phone_number})"



class TelecomSummary(models.Model):
    phone_number = models.CharField(max_length=15, unique=True)
    name = models.CharField(max_length=150)

    last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    second_last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    third_last_month_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    avg_bill_last_12_months = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )



    class Meta:
        db_table = "telecom_summary"

    def __str__(self):
        return f"{self.phone_number} - {self.name}"




class GasSummary(models.Model):
    phone_number = models.CharField(max_length=15)
    name = models.CharField(max_length=150, blank=True)

    # e.g. "Monthly", "Once in 2 months", "Rare"
    frequency = models.CharField(max_length=50)

    last_bill_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )

    avg_bill_last_3_months = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )



    class Meta:
        db_table = "gas_summary"

    def __str__(self):
        return f"{self.phone_number} - {self.frequency}"



class BankingSummary(models.Model):
    phone_number = models.CharField(max_length=15, unique=True)
    name = models.CharField(max_length=150, blank=True)

    avg_balance = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Average balance over last 6–12 months",
    )

    number_of_loans = models.IntegerField(default=0)
    total_emi_per_month = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
    )

    number_of_due_delays = models.IntegerField(
        default=0,
        help_text="Count of delayed EMIs / payments",
    )

    cash_inflow = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Total monthly inflow (salary, credits)",
    )
    cash_outflow = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Total monthly outflow (spends, EMIs, etc.)",
    )



    class Meta:
        db_table = "banking_summary"

    def __str__(self):
        return f"{self.phone_number} - Loans: {self.number_of_loans}"
