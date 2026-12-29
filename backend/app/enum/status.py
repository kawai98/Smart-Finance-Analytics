import enum


class ImportStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "proccesing"
    COMPLETED = "completed"
    FAILED = "failed"
