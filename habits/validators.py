from rest_framework import serializers


def validate_habit(data):
    """
Validator for the Habit model
Checks all core SkyPro business rules
    """

    is_pleasant = data.get("is_pleasant")
    related_habit = data.get("related_habit")
    reward = data.get("reward")
    periodicity = data.get("periodicity")

    # 1️⃣ You cannot specify both a reward and a pleasant habit at the same time
    if is_pleasant and reward:
        raise serializers.ValidationError(
            "A pleasant habit cannot have a reward."
        )

    # 2️⃣ A pleasant habit cannot have a related habit
    if is_pleasant and related_habit:
        raise serializers.ValidationError(
            "A pleasant habit cannot have a related habit"
        )

    # 3️⃣ A habit cannot have an unpleasant habit as its related habit
    if related_habit and not related_habit.is_pleasant:
        raise serializers.ValidationError(
            "The related habit must be pleasant"
        )

    # 4️⃣ A habit cannot be linked to itself
    if related_habit and data.get("id") == related_habit.id:
        raise serializers.ValidationError(
            "A habit cannot be linked to itself."
        )

    # 5️⃣ Frequency cannot exceed 7 days
    if periodicity and periodicity > 7:
        raise serializers.ValidationError(
            "Frequency cannot exceed 7 days."
        )

    return data
