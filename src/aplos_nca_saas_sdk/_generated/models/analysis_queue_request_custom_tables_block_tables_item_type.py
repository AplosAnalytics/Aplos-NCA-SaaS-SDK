from enum import Enum


class AnalysisQueueRequestCustomTablesBlockTablesItemType(str, Enum):
    INDIVIDUAL_CONCENTRATIONS = "individual_concentrations"
    INDIVIDUAL_PK_PARAMETERS = "individual_pk_parameters"
    INDIVIDUAL_SUMMARY_CONCENTRATIONS = "individual_summary_concentrations"
    INDIVIDUAL_SUMMARY_PK_PARAMETERS = "individual_summary_pk_parameters"
    INDIVIDUAL_TABLE = "individual_table"
    SUMMARY_CONCENTRATIONS = "summary_concentrations"
    SUMMARY_PK_PARAMETERS = "summary_pk_parameters"
    SUMMARY_TABLE = "summary_table"

    def __str__(self) -> str:
        return str(self.value)
