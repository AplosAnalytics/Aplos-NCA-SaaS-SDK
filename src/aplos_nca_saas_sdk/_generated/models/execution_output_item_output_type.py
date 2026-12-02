from enum import Enum


class ExecutionOutputItemOutputType(str, Enum):
    CUSTOM_PLOTS = "custom_plots"
    CUSTOM_TABLES = "custom_tables"

    def __str__(self) -> str:
        return str(self.value)
