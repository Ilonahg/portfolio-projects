from rest_framework import viewsets, permissions
from django.db.models import Q
from .models import Habit
from .serializers import HabitSerializer


class HabitViewSet(viewsets.ModelViewSet):
    """
ViewSet for managing habits.

Implements CRUD operations:
- creating, editing, and deleting habits of the current user;
- viewing own habits;
- viewing public habits of other users.
    """

    queryset = Habit.objects.all()
    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
   Returns the habits available to the user.

    The user sees:
    - their own habits;
    - public habits of other users.
        """
        return Habit.objects.filter(Q(user=self.request.user) | Q(is_public=True))

    def perform_create(self, serializer):
        """
    Assigns the current user when creating a habit.

    This ensures that each habit belongs to the user who created it.
        """
        serializer.save(user=self.request.user)
