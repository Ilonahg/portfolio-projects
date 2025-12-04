from datetime import timedelta
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from habits.models import Habit

User = get_user_model()


class HabitTests(APITestCase):
    """
Test suite for verifying the CRUD functionality of the Habit model.

It checks:
- creating a habit;
- retrieving the list of habits (with pagination);
- updating a habit;
- deleting a habit;
- string representation of the model.
    """

    def setUp(self):
        """Creates a test user and authenticates them"""
        self.user = User.objects.create_user(
            email="test@example.com",
            username="testuser",
            password="testpass123"
        )
        self.client.force_authenticate(user=self.user)
        self.habit_url = reverse("habit-list")

    def test_create_habit(self):
        """Checks creating a new habit by the user"""
        data = {
            "action": "Пить воду",
            "place": "Дом",
            "time": "08:00:00",
            "time_to_complete": "00:01:30",
            "is_pleasant": False,
            "is_public": True,
            "periodicity": 1,  # now a numeric field (days)
        }
        response = self.client.post(self.habit_url, data, format="json")

        if response.status_code != status.HTTP_201_CREATED:
            print("\nОшибка при создании:", response.data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Habit.objects.exists())

    def test_get_habits_list(self):
        """Checks retrieving the list of habits (considering pagination)"""
        Habit.objects.create(
            user=self.user,
            action="Run",
            place="Park",
            time="07:00:00",
            time_to_complete=timedelta(minutes=2),
        )

        response = self.client.get(self.habit_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Check that results are present
        results = response.data.get("results", response.data)
        self.assertGreaterEqual(len(results), 1)

    def test_update_habit(self):
        """Checks the ability to update a habit"""
        habit = Habit.objects.create(
            user=self.user,
            action="read books",
            place="Home",
            time="22:00:00",
            time_to_complete=timedelta(minutes=1),
        )
        url = reverse("habit-detail", args=[habit.id])
        data = {"action": "read 10 pages"}

        response = self.client.patch(url, data, format="json")

        if response.status_code != status.HTTP_200_OK:
            print("\nError while updating:", response.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        habit.refresh_from_db()
        self.assertEqual(habit.action, "Read 10 pages")

    def test_delete_habit(self):
        """Checks deleting a habit by the user"""
        habit = Habit.objects.create(
            user=self.user,
            action="Meditate",
            place="Room",
            time="06:00:00",
            time_to_complete=timedelta(minutes=1),
        )
        url = reverse("habit-detail", args=[habit.id])

        response = self.client.delete(url)

        if response.status_code != status.HTTP_204_NO_CONTENT:
            print("\nError while deleting:", response.data)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Habit.objects.filter(id=habit.id).exists())

    def test_habit_str(self):
        """Checks the string representation of the Habit model"""
        habit = Habit.objects.create(
            user=self.user,
            action="Test action",
            place="Office",
            time="09:00:00",
            time_to_complete=timedelta(minutes=1),
        )

        expected_str = f"{habit.action} ({habit.user})"
        self.assertEqual(str(habit), expected_str)
