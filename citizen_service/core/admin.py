from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import (
    Aadhar,
    UidaiProfile,
    ElectricitySummary,
    TelecomSummary,
    GasSummary,
    BankingSummary,
)




@admin.register(UidaiProfile)
class UidaiProfileAdmin(ImportExportModelAdmin):
    pass

@admin.register(TelecomSummary)
class TelecomSummaryAdmin(ImportExportModelAdmin):
    pass

@admin.register(ElectricitySummary)
class ElectricitySummaryAdmin(ImportExportModelAdmin):
    pass

@admin.register(GasSummary)
class GasSummaryAdmin(ImportExportModelAdmin):
    pass

@admin.register(BankingSummary)
class BankingSummaryAdmin(ImportExportModelAdmin):
    pass

@admin.register(Aadhar)
class AadharAdmin(ImportExportModelAdmin):
    pass
