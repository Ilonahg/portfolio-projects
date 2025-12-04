from django.db import models
from django.conf import settings
from datetime import timedelta
from django.core.validators import MinValueValidator, MaxValueValidator


class Habit(models.Model):
    """
   Habit model

   Describes a user's habit, including the action, location, time,
   frequency, reward, and public visibility flag
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="habits",
        verbose_name="Пользователь"
    )
    action = models.CharField(
        max_length=255,
        verbose_name="Действие",
        help_text="The action that needs to be performed"
    )
    place = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Place",
        help_text="The place where the habit is performed"
    )
    time = models.TimeField(
        verbose_name="Execution time",
        help_text="The time when the habit should be performed"
    )
    time_to_complete = models.DurationField(
        default=timedelta(minutes=2),
        verbose_name="Time required to complete the habit",
        help_text="Estimated time to complete the habit (up to 120 seconds)"
    )
    is_pleasant = models.BooleanField(
        default=False,
        verbose_name="Indicator of a pleasant habit",
        help_text="Indicates whether the habit is pleasant"
    )
    is_public = models.BooleanField(
        default=True,
        verbose_name="Public habit",
        help_text="If true, the habit is visible to other users"
    )
    periodicity = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(7)],
        verbose_name="Frequency (in days)",
        help_text="How often the habit is performed (from 1 to 7 days)"
    )
    reward = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Reward",
        help_text="How the user will reward themselves for completing the habit"
    )
    related_habit = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="linked_habits",
        verbose_name="Related habit",
        help_text="A pleasant habit associated with completing the main habit"
    )

    def __str__(self):
        """Returns the string representation of the habit"""
        return f"{self.action} ({self.user})"

    class Meta:
        """Habit model metadata"""
        verbose_name = "Habit"
        verbose_name_plural = "Habits"
