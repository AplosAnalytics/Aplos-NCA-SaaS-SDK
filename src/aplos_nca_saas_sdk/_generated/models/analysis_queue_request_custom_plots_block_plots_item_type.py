from enum import Enum


class AnalysisQueueRequestCustomPlotsBlockPlotsItemType(str, Enum):
    ALL_INDIVIDUAL_LINEAR = "all_individual_linear"
    ALL_INDIVIDUAL_SEMILOG = "all_individual_semilog"
    BOX_PLOT = "box_plot"
    GROUPED_BAR_PLOT_MEAN_SD = "grouped_bar_plot_mean_sd"
    GROUPED_BAR_PLOT_STATISTICAL = "grouped_bar_plot_statistical"
    INDIVIDUAL_LINEAR = "individual_linear"
    INDIVIDUAL_SEMILOG = "individual_semilog"
    INDIVIDUAL_THALF = "individual_thalf"
    MEAN_LINEAR = "mean_linear"
    MEAN_SEMILOG = "mean_semilog"
    SCATTER_PLOT = "scatter_plot"

    def __str__(self) -> str:
        return str(self.value)
