from django.db import models
from django.contrib.auth.models import AbstractUser


# Custom User Model
class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username


# Loan Application Model
class LoanApplication(models.Model):
    MARITAL_CHOICES = [
        ("single", "Single"),
        ("married", "Married"),
        ("divorced", "Divorced"),
        ("widowed", "Widowed"),
    ]

    EDUCATION_CHOICES = [
        ("none", "None"),
        ("primary", "Primary"),
        ("secondary", "Secondary"),
        ("tertiary", "Tertiary"),
        ("postgraduate", "Postgraduate"),
    ]

    EMPLOYMENT_CHOICES = [
        ("employed", "Employed"),
        ("self-employed", "Self-Employed"),
        ("unemployed", "Unemployed"),
        ("student", "Student"),
        ("retired", "Retired"),
    ]

    PREDICTION_CHOICES = [
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
    ]

    applicant_user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="loan_applications"
    )
    marital_status = models.CharField(max_length=50, choices=MARITAL_CHOICES)
    education = models.CharField(max_length=100, choices=EDUCATION_CHOICES)
    employment_status = models.CharField(max_length=50, choices=EMPLOYMENT_CHOICES)
    loan_amount = models.DecimalField(max_digits=10, decimal_places=2)
    income = models.DecimalField(max_digits=10, decimal_places=2)
    prediction = models.CharField(
        max_length=50, choices=PREDICTION_CHOICES, blank=True, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant_user.username} - {self.prediction or 'Pending'}"
