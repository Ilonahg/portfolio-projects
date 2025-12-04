"""
Routes for working with users:

registration,

authentication (JWT),

token refresh.
"""

from django.urls import path
from .views import UserRegisterView, CustomTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # Registration of a new user
    path("register/", UserRegisterView.as_view(), name="register"),

    # Authentication via email and retrieval of a token pair (access + refresh)
    path("login/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),

    # Refreshing the access token using the refresh token
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
