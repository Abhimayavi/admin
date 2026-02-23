from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt
import json

from django.contrib.auth import authenticate, login
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import RecipeSerializer


# ---------------------------
# ADMIN REGISTER (API)
# ---------------------------
@csrf_exempt
def admin_register(request):
    if request.method == "POST":
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")
        email = data.get("email")

        if not username or not password or not email:
            return JsonResponse({"message": "All fields are required"}, status=400)

        return JsonResponse({
            "message": "Registration successful",
            "username": username,
            "email": email
        }, status=201)

    return JsonResponse({"error": "POST method required"}, status=400)


# ---------------------------
# ADMIN LOGIN (API - POSTMAN)
# ---------------------------
@csrf_exempt
def admin_login_api(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")
        password = data.get("password")

        if email == "abhi@gmail.com" and password == "123456":
            return JsonResponse({"message": "Login success"})
        else:
            return JsonResponse({"message": "Invalid credentials"}, status=401)

    return JsonResponse({"error": "POST method required"}, status=400)


# ---------------------------
# ADD RECIPE (API)
# ---------------------------
@api_view(['POST'])
def add_recipe(request):
    serializer = RecipeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Recipe added successfully"},
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------------------------
# ADMIN LOGIN (HTML FORM)
# ---------------------------
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect("overview")

    return render(request, "adminlogin.html")


# ---------------------------
# PAGES (NO REDIRECT LOOP)
# ---------------------------
def recipe_overview(request):
    return render(request, "overview.html")


def recipe_details(request, pk):
    return render(request, "recipedetails.html", {"id": pk})


def user_listing(request):
    return render(request, "userlisting.html")


def user_details(request, pk):
    return render(request, "userdetails.html", {"id": pk})


def report_page(request):
    return render(request, "report.html")


def login(request):
    return render(request, "adminlogin.html")
