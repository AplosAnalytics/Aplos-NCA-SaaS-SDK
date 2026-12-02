from enum import Enum


class AnalysisQueueRequestCustomCalculationsBlockCalculationsItemType(str, Enum):
    ADD_COLUMN = "add_column"
    CONCATENATE = "concatenate"
    CONDITIONAL = "conditional"
    CONVERSION = "conversion"
    CONVERT_TYPES = "convert_types"
    COUNT_RECORDS = "count_records"
    DELETE_COLUMN = "delete_column"
    FIND_REPLACE = "find_replace"
    GROUPING = "grouping"
    MAPPING = "mapping"
    MAX = "max"
    MAX_VALUE = "max_value"
    MIN = "min"
    MIN_VALUE = "min_value"
    NULL_REPLACEMENT = "null_replacement"
    NUMERICAL_FORMAT = "numerical_format"
    NUMERIC_COMPARISON = "numeric_comparison"
    RATIO = "ratio"
    ROUND_FLOAT_TO_INT = "round_float_to_int"
    SORT = "sort"
    TERMINAL_SLOPE_SELECTION = "terminal_slope_selection"
    TEXT_COMPARISON = "text_comparison"
    TRIM_TEXT = "trim_text"
    TRIM_WHITESPACE = "trim_whitespace"

    def __str__(self) -> str:
        return str(self.value)
