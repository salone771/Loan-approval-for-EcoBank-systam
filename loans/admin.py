from django.contrib import admin
from .models import LoanApplication, CustomUser

@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'applicant_user', 'loan_amount', 'income', 'prediction', 'created_at')
    list_filter = ('marital_status', 'education', 'employment_status', 'prediction')
    search_fields = ('applicant_user__username',)

admin.site.register(CustomUser)
