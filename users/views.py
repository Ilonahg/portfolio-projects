from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import generics, permissions, status
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework.serializers import ModelSerializer

User = get_user_model()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
Custom serializer for JWT.
Authentication is performed using email instead of username.
    """

    @classmethod
    def get_token(cls, user):
        """Add useful information about the user to the token."""
        token = super().get_token(user)
        token["email"] = user.email
        token["first_name"] = user.first_name
        token["last_name"] = user.last_name
        return token


class CustomTokenObtainPairView(TokenObtainPairView):
    """
Returns a pair of tokens (access and refresh)
upon successful authentication using email and password.
    """
    serializer_class = CustomTokenObtainPairSerializer


class UserRegisterSerializer(ModelSerializer):
    """
Serializer for user registration.
Creates a new user with an email and password.
    """

    class Meta:
        model = User
        fields = ("email", "first_name", "last_name", "password")

    def create(self, validated_data):
        """Creating a user with a hashed password."""
        user = User.objects.create_user(**validated_data)
        return user


class UserRegisterView(generics.CreateAPIView):
    """
    Endpoint for registering new users.
    """
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        """Creates a user and returns a success message."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message":"User successfully registered!"},
            status=status.HTTP_201_CREATED
        )
