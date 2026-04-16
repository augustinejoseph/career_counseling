import phonenumbers
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers


def normalize_and_validate_phone(value: str) -> str:
    raw = (value or "").strip()
    if not raw:
        raise serializers.ValidationError("Phone number is required.")
    try:
        parsed = phonenumbers.parse(raw, None)
    except phonenumbers.NumberParseException as exc:
        raise serializers.ValidationError("Enter a valid phone number.") from exc
    if not phonenumbers.is_valid_number(parsed):
        raise serializers.ValidationError("Enter a valid phone number.")
    return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)


def validate_phone_model(value: str) -> str:
    """For model field validators (Django admin / Model.clean)."""
    try:
        return normalize_and_validate_phone(value)
    except serializers.ValidationError as exc:
        raise DjangoValidationError(exc.detail) from exc
