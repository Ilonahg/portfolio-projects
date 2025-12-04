"""
Main routing file for the Habit Tracker project

Includes:
Admin panel
Routes for users (registration, JWT authentication)
Routes for habits
Swagger and ReDoc documentation
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# === Swagger configuration ===
schema_view = get_schema_view(
    openapi.Info(
        title="Habit Tracker API",
        default_version="v1",
        description="Документация для API курсового проекта Habit Tracker",
        contact=openapi.Contact(email="support@habit-tracker.local"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# === main paths ===
urlpatterns = [
    path("admin/", admin.site.urls),

    # Users: registration and JWT authentication
    path("api/users/", include("users.urls")),

    # Habits (CRUD, public habits, pagination, etc.)
    path("api/habits/", include("habits.urls")),

    # Swagger and ReDoc — documentation API
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]
