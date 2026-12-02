from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analysis_queue_request_calculation_block import (
        AnalysisQueueRequestCalculationBlock,
    )
    from ..models.analysis_queue_request_custom_calculations_block import (
        AnalysisQueueRequestCustomCalculationsBlock,
    )
    from ..models.analysis_queue_request_custom_plots_block import (
        AnalysisQueueRequestCustomPlotsBlock,
    )
    from ..models.analysis_queue_request_custom_report import (
        AnalysisQueueRequestCustomReport,
    )
    from ..models.analysis_queue_request_custom_reports_block import (
        AnalysisQueueRequestCustomReportsBlock,
    )
    from ..models.analysis_queue_request_custom_tables_block import (
        AnalysisQueueRequestCustomTablesBlock,
    )
    from ..models.analysis_queue_request_data_cleaning_block import (
        AnalysisQueueRequestDataCleaningBlock,
    )
    from ..models.analysis_queue_request_metadata import AnalysisQueueRequestMetadata
    from ..models.analysis_queue_request_pk_fit_prediction_calculations import (
        AnalysisQueueRequestPkFitPredictionCalculations,
    )
    from ..models.analysis_queue_request_pk_fit_results_calculations import (
        AnalysisQueueRequestPkFitResultsCalculations,
    )


T = TypeVar("T", bound="AnalysisQueueRequest")


@_attrs_define
class AnalysisQueueRequest:
    """Request body to queue a workflow for processing. The body carries an entry point plus exactly one workflow-config
    block that determines the workflow type: `calculation` (NCA analysis), `data_cleaning`, `custom_calculations`,
    `custom_plots`, `custom_tables`, or `custom_reports`. The entry point is `fileId` for a fresh file-based run
    (analysis, data-cleaning) or `parentExecutionId` for a run that chains off a prior execution. The
    custom_calculations step may additionally take the optional rule-backed sibling sets `pk_fit_results_calculations`
    and `pk_fit_prediction_calculations` (`pkFitResultsCalculations` / `pkFitPredictionCalculations` on the wire); any
    combination of the three is valid. See the named examples for a full body per workflow type. Fields are
    intentionally open (additionalProperties) because the config blocks evolve independently of this envelope; block
    schemas are code-driven from each owning module's Block_Schema_Export, falling back to a loose object where a module
    has not yet published one.

        Attributes:
            file_id (str | Unset): Entry point for a file-based run: the id of a previously-uploaded input file (from the
                file upload response). Mutually exclusive with parentExecutionId.
            parent_execution_id (str | Unset): Entry point for a chained run (custom_calculations, custom_plots,
                custom_tables, custom_reports): the execution this run builds on. Mutually exclusive with fileId.
            name (str | Unset): A human-friendly name for this execution.
            version (str | Unset): Optional config/schema version for the workflow-config block (e.g. data-cleaning sends
                "3.0.1"). Example: 3.0.1.
            metadata (AnalysisQueueRequestMetadata | Unset): Optional caller-defined metadata stored with the execution
                (e.g. project id, tags).
            calculation (AnalysisQueueRequestCalculationBlock | Unset): NCA calculation configuration (the 'calculation'
                workflow-config block). Generated from the ParameterAttributes model owned by the analysis engine; do not edit
                by hand.
            data_cleaning (AnalysisQueueRequestDataCleaningBlock | Unset): Data-cleaning configuration (the 'data_cleaning'
                workflow-config block). Generated from the data-cleaning rule registry; do not edit by hand.
            custom_calculations (AnalysisQueueRequestCustomCalculationsBlock | Unset): Custom post-analysis calculations
                configuration (the 'custom_calculations' workflow-config block). Generated from the calculation registries; do
                not edit by hand.
            pk_fit_results_calculations (AnalysisQueueRequestPkFitResultsCalculations | Unset): Optional (NE-1995) sibling
                of custom_calculations, sent as `pkFitResultsCalculations` (camelCase on the wire). Same shape as
                custom_calculations ({calculations: [...], output: {sort: [...]}}) but rule-backed entries only: each entry
                carries sourceSchema "rule_schema" and a Data-Cleaning rule `type`. Runs against pk-fit-results.csv and produces
                pk-fit-results-custom-calcs.csv. Any combination of customCalculations, pkFitResultsCalculations and
                pkFitPredictionCalculations is valid, including fit-only; requests without it behave exactly as before.
            pk_fit_prediction_calculations (AnalysisQueueRequestPkFitPredictionCalculations | Unset): Optional (NE-1995)
                sibling of custom_calculations, sent as `pkFitPredictionCalculations` (camelCase on the wire). Same shape as
                custom_calculations ({calculations: [...], output: {sort: [...]}}) but rule-backed entries only: each entry
                carries sourceSchema "rule_schema" and a Data-Cleaning rule `type`. Runs against pk-fit-prediction.csv and
                produces pk-fit-prediction-custom-calcs.csv. Any combination of customCalculations, pkFitResultsCalculations and
                pkFitPredictionCalculations is valid, including fit-only; requests without it behave exactly as before.
            custom_plots (AnalysisQueueRequestCustomPlotsBlock | Unset): Custom plotting configuration (the 'custom_plots'
                workflow-config block). Generated from the plot registry; do not edit by hand.
            custom_tables (AnalysisQueueRequestCustomTablesBlock | Unset): Custom tables configuration (the 'custom_tables'
                workflow-config block). Generated from the table-data registry; do not edit by hand.
            custom_report (AnalysisQueueRequestCustomReport | Unset):
            custom_reports (AnalysisQueueRequestCustomReportsBlock | Unset): Custom report configuration (the
                'custom_reports' workflow-config block; also accepted as the deprecated singular 'custom_report'). Assembles a
                document from a template plus sections. Loose by design — report items are lightweight refs enriched at runtime;
                per-item detail is documented by the named request examples.
    """

    file_id: str | Unset = UNSET
    parent_execution_id: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    metadata: AnalysisQueueRequestMetadata | Unset = UNSET
    calculation: AnalysisQueueRequestCalculationBlock | Unset = UNSET
    data_cleaning: AnalysisQueueRequestDataCleaningBlock | Unset = UNSET
    custom_calculations: AnalysisQueueRequestCustomCalculationsBlock | Unset = UNSET
    pk_fit_results_calculations: (
        AnalysisQueueRequestPkFitResultsCalculations | Unset
    ) = UNSET
    pk_fit_prediction_calculations: (
        AnalysisQueueRequestPkFitPredictionCalculations | Unset
    ) = UNSET
    custom_plots: AnalysisQueueRequestCustomPlotsBlock | Unset = UNSET
    custom_tables: AnalysisQueueRequestCustomTablesBlock | Unset = UNSET
    custom_report: AnalysisQueueRequestCustomReport | Unset = UNSET
    custom_reports: AnalysisQueueRequestCustomReportsBlock | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_id = self.file_id

        parent_execution_id = self.parent_execution_id

        name = self.name

        version = self.version

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        calculation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calculation, Unset):
            calculation = self.calculation.to_dict()

        data_cleaning: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_cleaning, Unset):
            data_cleaning = self.data_cleaning.to_dict()

        custom_calculations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_calculations, Unset):
            custom_calculations = self.custom_calculations.to_dict()

        pk_fit_results_calculations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pk_fit_results_calculations, Unset):
            pk_fit_results_calculations = self.pk_fit_results_calculations.to_dict()

        pk_fit_prediction_calculations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pk_fit_prediction_calculations, Unset):
            pk_fit_prediction_calculations = (
                self.pk_fit_prediction_calculations.to_dict()
            )

        custom_plots: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_plots, Unset):
            custom_plots = self.custom_plots.to_dict()

        custom_tables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_tables, Unset):
            custom_tables = self.custom_tables.to_dict()

        custom_report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_report, Unset):
            custom_report = self.custom_report.to_dict()

        custom_reports: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_reports, Unset):
            custom_reports = self.custom_reports.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_id is not UNSET:
            field_dict["fileId"] = file_id
        if parent_execution_id is not UNSET:
            field_dict["parentExecutionId"] = parent_execution_id
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if calculation is not UNSET:
            field_dict["calculation"] = calculation
        if data_cleaning is not UNSET:
            field_dict["data_cleaning"] = data_cleaning
        if custom_calculations is not UNSET:
            field_dict["custom_calculations"] = custom_calculations
        if pk_fit_results_calculations is not UNSET:
            field_dict["pk_fit_results_calculations"] = pk_fit_results_calculations
        if pk_fit_prediction_calculations is not UNSET:
            field_dict["pk_fit_prediction_calculations"] = (
                pk_fit_prediction_calculations
            )
        if custom_plots is not UNSET:
            field_dict["custom_plots"] = custom_plots
        if custom_tables is not UNSET:
            field_dict["custom_tables"] = custom_tables
        if custom_report is not UNSET:
            field_dict["custom_report"] = custom_report
        if custom_reports is not UNSET:
            field_dict["custom_reports"] = custom_reports

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.analysis_queue_request_calculation_block import (
            AnalysisQueueRequestCalculationBlock,
        )
        from ..models.analysis_queue_request_custom_calculations_block import (
            AnalysisQueueRequestCustomCalculationsBlock,
        )
        from ..models.analysis_queue_request_custom_plots_block import (
            AnalysisQueueRequestCustomPlotsBlock,
        )
        from ..models.analysis_queue_request_custom_report import (
            AnalysisQueueRequestCustomReport,
        )
        from ..models.analysis_queue_request_custom_reports_block import (
            AnalysisQueueRequestCustomReportsBlock,
        )
        from ..models.analysis_queue_request_custom_tables_block import (
            AnalysisQueueRequestCustomTablesBlock,
        )
        from ..models.analysis_queue_request_data_cleaning_block import (
            AnalysisQueueRequestDataCleaningBlock,
        )
        from ..models.analysis_queue_request_metadata import (
            AnalysisQueueRequestMetadata,
        )
        from ..models.analysis_queue_request_pk_fit_prediction_calculations import (
            AnalysisQueueRequestPkFitPredictionCalculations,
        )
        from ..models.analysis_queue_request_pk_fit_results_calculations import (
            AnalysisQueueRequestPkFitResultsCalculations,
        )

        d = dict(src_dict)
        file_id = d.pop("fileId", UNSET)

        parent_execution_id = d.pop("parentExecutionId", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: AnalysisQueueRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = AnalysisQueueRequestMetadata.from_dict(_metadata)

        _calculation = d.pop("calculation", UNSET)
        calculation: AnalysisQueueRequestCalculationBlock | Unset
        if isinstance(_calculation, Unset):
            calculation = UNSET
        else:
            calculation = AnalysisQueueRequestCalculationBlock.from_dict(_calculation)

        _data_cleaning = d.pop("data_cleaning", UNSET)
        data_cleaning: AnalysisQueueRequestDataCleaningBlock | Unset
        if isinstance(_data_cleaning, Unset):
            data_cleaning = UNSET
        else:
            data_cleaning = AnalysisQueueRequestDataCleaningBlock.from_dict(
                _data_cleaning
            )

        _custom_calculations = d.pop("custom_calculations", UNSET)
        custom_calculations: AnalysisQueueRequestCustomCalculationsBlock | Unset
        if isinstance(_custom_calculations, Unset):
            custom_calculations = UNSET
        else:
            custom_calculations = AnalysisQueueRequestCustomCalculationsBlock.from_dict(
                _custom_calculations
            )

        _pk_fit_results_calculations = d.pop("pk_fit_results_calculations", UNSET)
        pk_fit_results_calculations: (
            AnalysisQueueRequestPkFitResultsCalculations | Unset
        )
        if isinstance(_pk_fit_results_calculations, Unset):
            pk_fit_results_calculations = UNSET
        else:
            pk_fit_results_calculations = (
                AnalysisQueueRequestPkFitResultsCalculations.from_dict(
                    _pk_fit_results_calculations
                )
            )

        _pk_fit_prediction_calculations = d.pop("pk_fit_prediction_calculations", UNSET)
        pk_fit_prediction_calculations: (
            AnalysisQueueRequestPkFitPredictionCalculations | Unset
        )
        if isinstance(_pk_fit_prediction_calculations, Unset):
            pk_fit_prediction_calculations = UNSET
        else:
            pk_fit_prediction_calculations = (
                AnalysisQueueRequestPkFitPredictionCalculations.from_dict(
                    _pk_fit_prediction_calculations
                )
            )

        _custom_plots = d.pop("custom_plots", UNSET)
        custom_plots: AnalysisQueueRequestCustomPlotsBlock | Unset
        if isinstance(_custom_plots, Unset):
            custom_plots = UNSET
        else:
            custom_plots = AnalysisQueueRequestCustomPlotsBlock.from_dict(_custom_plots)

        _custom_tables = d.pop("custom_tables", UNSET)
        custom_tables: AnalysisQueueRequestCustomTablesBlock | Unset
        if isinstance(_custom_tables, Unset):
            custom_tables = UNSET
        else:
            custom_tables = AnalysisQueueRequestCustomTablesBlock.from_dict(
                _custom_tables
            )

        _custom_report = d.pop("custom_report", UNSET)
        custom_report: AnalysisQueueRequestCustomReport | Unset
        if isinstance(_custom_report, Unset):
            custom_report = UNSET
        else:
            custom_report = AnalysisQueueRequestCustomReport.from_dict(_custom_report)

        _custom_reports = d.pop("custom_reports", UNSET)
        custom_reports: AnalysisQueueRequestCustomReportsBlock | Unset
        if isinstance(_custom_reports, Unset):
            custom_reports = UNSET
        else:
            custom_reports = AnalysisQueueRequestCustomReportsBlock.from_dict(
                _custom_reports
            )

        analysis_queue_request = cls(
            file_id=file_id,
            parent_execution_id=parent_execution_id,
            name=name,
            version=version,
            metadata=metadata,
            calculation=calculation,
            data_cleaning=data_cleaning,
            custom_calculations=custom_calculations,
            pk_fit_results_calculations=pk_fit_results_calculations,
            pk_fit_prediction_calculations=pk_fit_prediction_calculations,
            custom_plots=custom_plots,
            custom_tables=custom_tables,
            custom_report=custom_report,
            custom_reports=custom_reports,
        )

        analysis_queue_request.additional_properties = d
        return analysis_queue_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
