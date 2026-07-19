from django.shortcuts import render, redirect
import random

def register(request):
    if request.method == "POST":
        mobile = request.POST["mobile"]

        otp = str(random.randint(100000, 999999))

        # Save in session
        request.session["mobile"] = mobile
        request.session["otp"] = otp

        print("OTP:", otp)

        return redirect("verify")

    return render(request, "register.html")


def verify(request):
    if request.method == "POST":
        user_otp = request.POST["otp"]

        if user_otp == request.session.get("otp"):
            return render(request, "success.html")
        else:
            return render(request, "verify.html", {"error": "Invalid OTP"})

    return render(request, "verify.html")