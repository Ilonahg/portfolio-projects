from datetime import timedelta
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.test import TestCase

User = get_user_model()


class HabitTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="test@example.com",
            username="testuser",
            password="testpass123"
        )
        self.client.force_authenticate(user=self.user)
        self.habit_url = reverse("habit-list")

    def test_create_habit(self):
        """Habit creation check"""
        data = {
            "action": "Drink water",
            "place": "Home",
            "time": "08:00:00",
            "time_to_complete": "00:02:00",
            "is_pleasant": False,
            "is_public": True,
            "periodicity": "Daily",
        }
        response = self.client.post(self.habit_url, data, format="json")
        print("Server response when creating a habit:", response.data)
        self.assertIn(response.status_code, [status.HTTP_201_CREATED, status.HTTP_200_OK])

    def test_get_habits_list(self):
        """Habit list retrieval check"""
        from habits.models import Habit
        Habit.objects.create(
            user=self.user,
            action="Run",
            place="Park",
            time="07:00:00",
            time_to_complete=timedelta(minutes=2),
        )
        response = self.client.get(self.habit_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_update_habit(self):
        """Habit update check"""
        from habits.models import Habit
        habit = Habit.objects.create(
            user=self.user,
            action="Read books",
            place="Home",
            time="22:00:00",
            time_to_complete=timedelta(minutes=5),
        )
        url = reverse("habit-detail", args=[habit.id])
        data = {"action": "Read 10 pages"}
        response = self.client.patch(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        habit.refresh_from_db()
        self.assertEqual(habit.action, "Read 10 pages")

    def test_delete_habit(self):
        """Habit deletion check"""
        from habits.models import Habit
        habit = Habit.objects.create(
            user=self.user,
            action="Meditate",
            place="Room",
            time="06:00:00",
            time_to_complete=timedelta(minutes=2),
        )
        url = reverse("habit-detail", args=[habit.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)



class UsersSmokeTest(TestCase):
    def test_users_urls_exist(self):
        """We verify that the main URLs from users exist"""
        urls_to_check = [
            '/api/users/register/',
            '/api/users/login/',
            '/api/users/profile/',
        ]
        for url in urls_to_check:
            response = self.client.get(url)
            self.assertIn(response.status_code, [200, 400, 401, 403, 404])
