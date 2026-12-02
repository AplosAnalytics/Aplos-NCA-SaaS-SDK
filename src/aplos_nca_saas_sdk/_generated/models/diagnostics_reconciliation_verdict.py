from enum import Enum


class DiagnosticsReconciliationVerdict(str, Enum):
    AGREE = "AGREE"
    COUNT_SHORTFALL = "COUNT_SHORTFALL"
    NO_RECORDS = "NO_RECORDS"
    OWNER_SPLIT = "OWNER_SPLIT"
    TENANT_EQ_OWNER = "TENANT_EQ_OWNER"
    WRONG_PARTITION_SUSPECTED = "WRONG_PARTITION_SUSPECTED"

    def __str__(self) -> str:
        return str(self.value)
