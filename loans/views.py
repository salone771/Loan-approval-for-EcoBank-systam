# loans/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser, LoanApplication
from .ml_utils import predict_loan

# -------------------------
# Signup view
# -------------------------
def signup_view(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        dob = request.POST.get('dob')
        address = request.POST.get('address')

        # Check if user already exists
        if CustomUser.objects.filter(username=email).exists():
            messages.error(request, "User with this email already exists.")
            return redirect('signup')

        # Create user
        user = CustomUser.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=full_name,  # Using first_name for full_name
            phone=phone,
            dob=dob,
            address=address
        )
        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'loans/signup.html')


# -------------------------
# Login view
# -------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('loan')  # Redirect to loan application page
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'loans/login.html')


# -------------------------
# Logout view
# -------------------------
def logout_view(request):
    logout(request)
    return redirect('login')


# -------------------------
# Loan application view
# -------------------------
@login_required(login_url='login')
def loan_view(request):
    prediction_text = None

    if request.method == 'POST':
        married = request.POST.get('married')
        education = request.POST.get('education')
        dob = request.POST.get('dob')
        employment = request.POST.get('employment')
        loan_amount = request.POST.get('loanAmount')
        income = request.POST.get('income')

        try:
            loan_amount = float(loan_amount)
            income = float(income)
        except (ValueError, TypeError):
            messages.error(request, "Invalid loan amount or income")
            return redirect('loan')

        # Predict loan eligibility
        prediction_text = predict_loan(
            marital_status=married,
            education=education,
            employment_status=employment,
            loan_amount=loan_amount,
            income=income
        )

        # Save application
        LoanApplication.objects.create(
            applicant_user=request.user,
            marital_status=married,
            education=education,
            dob=dob,
            employment_status=employment,
            loan_amount=loan_amount,
            income=income,
            prediction=prediction_text
        )

    return render(request, 'loans/loan.html', {'prediction': prediction_text})
