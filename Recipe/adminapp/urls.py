from django.urls import path
from . import views

urlpatterns = [
    # API
    path("admin/register/", views.admin_register),
    path("admin/login-api/", views.admin_login_api),
    path("add-recipe/", views.add_recipe),

    # Admin pages
    path("", views.admin_login, name="adminlogin"),
    path("overview/", views.recipe_overview, name="overview"),
    path("recipedetails/<int:pk>/", views.recipe_details, name="recipedetails"),
    path("userlisting/", views.user_listing, name="userlisting"),
    path("userdetails/<int:pk>/", views.user_details, name="userdetails"),
    path("report/", views.report_page, name="report"),
]
