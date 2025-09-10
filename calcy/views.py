from django.shortcuts import render
from django.http import JsonResponse
from .models import Calculation

def home(request):
    history = Calculation.objects.all().order_by('-created_at')[:5]  # last 5 calculations
    return render(request, "home.html", {"history": history})

def calculate(request):
    if request.method == "POST":
        num1 = float(request.POST.get("num1"))
        num2 = float(request.POST.get("num2"))
        op = request.POST.get("op")

        if op == "add":
            result = num1 + num2
        elif op == "sub":
            result = num1 - num2
        elif op == "mul":
            result = num1 * num2
        elif op == "div":
            result = num1 / num2 if num2 != 0 else "Infinity"
        else:
            return JsonResponse({"error": "Invalid operator"})

        # save to DB
        calc = Calculation.objects.create(num1=num1, num2=num2, operator=op, result=str(result))

        return JsonResponse({"result": result})
