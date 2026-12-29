"""Business tool interfaces (not implemented)."""


def lookup_medication(query: str) -> list[dict[str, str]]:
    raise NotImplementedError("Medication lookup is not implemented.")


def lookup_interactions(medications: list[str]) -> list[dict[str, str]]:
    raise NotImplementedError("Interaction lookup is not implemented.")


def create_reminder(message: str, scheduled_at: str) -> str:
    raise NotImplementedError("Reminder storage is not implemented.")
