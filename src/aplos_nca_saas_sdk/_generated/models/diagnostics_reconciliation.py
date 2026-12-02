from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.diagnostics_reconciliation_verdict import DiagnosticsReconciliationVerdict
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.diagnostics_reconciliation_aggregator_provenance import (
        DiagnosticsReconciliationAggregatorProvenance,
    )
    from ..models.diagnostics_reconciliation_authorization_mismatch_diagnostics_item import (
        DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem,
    )
    from ..models.diagnostics_reconciliation_files_item import (
        DiagnosticsReconciliationFilesItem,
    )
    from ..models.diagnostics_reconciliation_owner_partitions_item import (
        DiagnosticsReconciliationOwnerPartitionsItem,
    )
    from ..models.diagnostics_reconciliation_s3_vs_dynamo import (
        DiagnosticsReconciliationS3VsDynamo,
    )
    from ..models.diagnostics_reconciliation_status_counts import (
        DiagnosticsReconciliationStatusCounts,
    )


T = TypeVar("T", bound="DiagnosticsReconciliation")


@_attrs_define
class DiagnosticsReconciliation:
    """Per-execution reconciliation of DynamoDB CalculationRecords against the File records (DynamoDB/S3) those
    calculations produced (NE-1943 §5). Strictly read-only. Surfaces tenant/owner divergence, partition split, S3-vs-
    DynamoDB count discrepancies, aggregator completion provenance, and any AUTHORIZATION_MISMATCH diagnostics,
    separating VERIFIED facts from HYPOTHESIS. A single unresolved file is surfaced as a warning in `errors` with a
    partial verdict still returned (never a hard failure).

        Attributes:
            execution_id (str): The reconciled execution id.
            verdict (DiagnosticsReconciliationVerdict): The reconciliation verdict (precedence: wrong-partition > owner-
                split > shortfall > tenant==owner > agree).
            status_counts (DiagnosticsReconciliationStatusCounts): CalculationRecord counts by status.
            total_records (int): Sum of all status counts.
            completed_count (int): Number of COMPLETED CalculationRecords.
            distinct_owner_partition_count (int): Number of distinct (tenant,owner) partitions the calc files resolve under.
            multi_owner_split (bool): True when the calc files resolve under more than one distinct (tenant,owner)
                partition.
            files (list[DiagnosticsReconciliationFilesItem]): Each referenced File record, flattened.
            owner_partitions (list[DiagnosticsReconciliationOwnerPartitionsItem]): Per distinct (tenant,owner): the file
                count found under the calc category.
            s_3_vs_dynamo (DiagnosticsReconciliationS3VsDynamo): S3-vs-DynamoDB cross counts.
            aggregator_provenance (DiagnosticsReconciliationAggregatorProvenance): Completion provenance the aggregator
                persisted on the execution summary step (read model-drivenly).
            authorization_mismatch_diagnostics (list[DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem]): Any
                AUTHORIZATION_MISMATCH diagnostic events recorded for the execution (surfaced, not computed).
            verified_notes (list[str]): Facts established directly by this query.
            hypothesis_notes (list[str]): Interpretations that require further confirmation.
            errors (list[str]): Loud, non-fatal gather warnings (unresolved file / count error). Non-empty does not imply
                failure of the request.
            root_execution_id (None | str | Unset): Root execution id (reporting context only).
            expected_tenant_id (None | str | Unset): Tenant id resolved from the ExecutionSummary root record; drives wrong-
                partition detection.
            expected_owner_id (None | str | Unset): Owner id resolved from the ExecutionSummary root record; drives wrong-
                partition detection.
            category (None | str | Unset): Model-driven calc file category (calculations_category) the owner-scoped counts
                are taken under. Example: execution#exec-123#calculations.
            status_summary_error (None | str | Unset): Loud error string set when the status-count read failed; the message
                is also appended to `errors`.
            distinct_referenced_files (int | Unset): Distinct output_file_id values referenced by the records.
            total_partition_file_count (int | Unset): Sum of fileCount across all resolved (tenant,owner) partitions.
    """

    execution_id: str
    verdict: DiagnosticsReconciliationVerdict
    status_counts: DiagnosticsReconciliationStatusCounts
    total_records: int
    completed_count: int
    distinct_owner_partition_count: int
    multi_owner_split: bool
    files: list[DiagnosticsReconciliationFilesItem]
    owner_partitions: list[DiagnosticsReconciliationOwnerPartitionsItem]
    s_3_vs_dynamo: DiagnosticsReconciliationS3VsDynamo
    aggregator_provenance: DiagnosticsReconciliationAggregatorProvenance
    authorization_mismatch_diagnostics: list[
        DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem
    ]
    verified_notes: list[str]
    hypothesis_notes: list[str]
    errors: list[str]
    root_execution_id: None | str | Unset = UNSET
    expected_tenant_id: None | str | Unset = UNSET
    expected_owner_id: None | str | Unset = UNSET
    category: None | str | Unset = UNSET
    status_summary_error: None | str | Unset = UNSET
    distinct_referenced_files: int | Unset = UNSET
    total_partition_file_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        execution_id = self.execution_id

        verdict = self.verdict.value

        status_counts = self.status_counts.to_dict()

        total_records = self.total_records

        completed_count = self.completed_count

        distinct_owner_partition_count = self.distinct_owner_partition_count

        multi_owner_split = self.multi_owner_split

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        owner_partitions = []
        for owner_partitions_item_data in self.owner_partitions:
            owner_partitions_item = owner_partitions_item_data.to_dict()
            owner_partitions.append(owner_partitions_item)

        s_3_vs_dynamo = self.s_3_vs_dynamo.to_dict()

        aggregator_provenance = self.aggregator_provenance.to_dict()

        authorization_mismatch_diagnostics = []
        for (
            authorization_mismatch_diagnostics_item_data
        ) in self.authorization_mismatch_diagnostics:
            authorization_mismatch_diagnostics_item = (
                authorization_mismatch_diagnostics_item_data.to_dict()
            )
            authorization_mismatch_diagnostics.append(
                authorization_mismatch_diagnostics_item
            )

        verified_notes = self.verified_notes

        hypothesis_notes = self.hypothesis_notes

        errors = self.errors

        root_execution_id: None | str | Unset
        if isinstance(self.root_execution_id, Unset):
            root_execution_id = UNSET
        else:
            root_execution_id = self.root_execution_id

        expected_tenant_id: None | str | Unset
        if isinstance(self.expected_tenant_id, Unset):
            expected_tenant_id = UNSET
        else:
            expected_tenant_id = self.expected_tenant_id

        expected_owner_id: None | str | Unset
        if isinstance(self.expected_owner_id, Unset):
            expected_owner_id = UNSET
        else:
            expected_owner_id = self.expected_owner_id

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        status_summary_error: None | str | Unset
        if isinstance(self.status_summary_error, Unset):
            status_summary_error = UNSET
        else:
            status_summary_error = self.status_summary_error

        distinct_referenced_files = self.distinct_referenced_files

        total_partition_file_count = self.total_partition_file_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "executionId": execution_id,
                "verdict": verdict,
                "statusCounts": status_counts,
                "totalRecords": total_records,
                "completedCount": completed_count,
                "distinctOwnerPartitionCount": distinct_owner_partition_count,
                "multiOwnerSplit": multi_owner_split,
                "files": files,
                "ownerPartitions": owner_partitions,
                "s3VsDynamo": s_3_vs_dynamo,
                "aggregatorProvenance": aggregator_provenance,
                "authorizationMismatchDiagnostics": authorization_mismatch_diagnostics,
                "verifiedNotes": verified_notes,
                "hypothesisNotes": hypothesis_notes,
                "errors": errors,
            }
        )
        if root_execution_id is not UNSET:
            field_dict["rootExecutionId"] = root_execution_id
        if expected_tenant_id is not UNSET:
            field_dict["expectedTenantId"] = expected_tenant_id
        if expected_owner_id is not UNSET:
            field_dict["expectedOwnerId"] = expected_owner_id
        if category is not UNSET:
            field_dict["category"] = category
        if status_summary_error is not UNSET:
            field_dict["statusSummaryError"] = status_summary_error
        if distinct_referenced_files is not UNSET:
            field_dict["distinctReferencedFiles"] = distinct_referenced_files
        if total_partition_file_count is not UNSET:
            field_dict["totalPartitionFileCount"] = total_partition_file_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.diagnostics_reconciliation_aggregator_provenance import (
            DiagnosticsReconciliationAggregatorProvenance,
        )
        from ..models.diagnostics_reconciliation_authorization_mismatch_diagnostics_item import (
            DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem,
        )
        from ..models.diagnostics_reconciliation_files_item import (
            DiagnosticsReconciliationFilesItem,
        )
        from ..models.diagnostics_reconciliation_owner_partitions_item import (
            DiagnosticsReconciliationOwnerPartitionsItem,
        )
        from ..models.diagnostics_reconciliation_s3_vs_dynamo import (
            DiagnosticsReconciliationS3VsDynamo,
        )
        from ..models.diagnostics_reconciliation_status_counts import (
            DiagnosticsReconciliationStatusCounts,
        )

        d = dict(src_dict)
        execution_id = d.pop("executionId")

        verdict = DiagnosticsReconciliationVerdict(d.pop("verdict"))

        status_counts = DiagnosticsReconciliationStatusCounts.from_dict(
            d.pop("statusCounts")
        )

        total_records = d.pop("totalRecords")

        completed_count = d.pop("completedCount")

        distinct_owner_partition_count = d.pop("distinctOwnerPartitionCount")

        multi_owner_split = d.pop("multiOwnerSplit")

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = DiagnosticsReconciliationFilesItem.from_dict(files_item_data)

            files.append(files_item)

        owner_partitions = []
        _owner_partitions = d.pop("ownerPartitions")
        for owner_partitions_item_data in _owner_partitions:
            owner_partitions_item = (
                DiagnosticsReconciliationOwnerPartitionsItem.from_dict(
                    owner_partitions_item_data
                )
            )

            owner_partitions.append(owner_partitions_item)

        s_3_vs_dynamo = DiagnosticsReconciliationS3VsDynamo.from_dict(
            d.pop("s3VsDynamo")
        )

        aggregator_provenance = DiagnosticsReconciliationAggregatorProvenance.from_dict(
            d.pop("aggregatorProvenance")
        )

        authorization_mismatch_diagnostics = []
        _authorization_mismatch_diagnostics = d.pop("authorizationMismatchDiagnostics")
        for (
            authorization_mismatch_diagnostics_item_data
        ) in _authorization_mismatch_diagnostics:
            authorization_mismatch_diagnostics_item = (
                DiagnosticsReconciliationAuthorizationMismatchDiagnosticsItem.from_dict(
                    authorization_mismatch_diagnostics_item_data
                )
            )

            authorization_mismatch_diagnostics.append(
                authorization_mismatch_diagnostics_item
            )

        verified_notes = cast(list[str], d.pop("verifiedNotes"))

        hypothesis_notes = cast(list[str], d.pop("hypothesisNotes"))

        errors = cast(list[str], d.pop("errors"))

        def _parse_root_execution_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        root_execution_id = _parse_root_execution_id(d.pop("rootExecutionId", UNSET))

        def _parse_expected_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_tenant_id = _parse_expected_tenant_id(d.pop("expectedTenantId", UNSET))

        def _parse_expected_owner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_owner_id = _parse_expected_owner_id(d.pop("expectedOwnerId", UNSET))

        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

        def _parse_status_summary_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_summary_error = _parse_status_summary_error(
            d.pop("statusSummaryError", UNSET)
        )

        distinct_referenced_files = d.pop("distinctReferencedFiles", UNSET)

        total_partition_file_count = d.pop("totalPartitionFileCount", UNSET)

        diagnostics_reconciliation = cls(
            execution_id=execution_id,
            verdict=verdict,
            status_counts=status_counts,
            total_records=total_records,
            completed_count=completed_count,
            distinct_owner_partition_count=distinct_owner_partition_count,
            multi_owner_split=multi_owner_split,
            files=files,
            owner_partitions=owner_partitions,
            s_3_vs_dynamo=s_3_vs_dynamo,
            aggregator_provenance=aggregator_provenance,
            authorization_mismatch_diagnostics=authorization_mismatch_diagnostics,
            verified_notes=verified_notes,
            hypothesis_notes=hypothesis_notes,
            errors=errors,
            root_execution_id=root_execution_id,
            expected_tenant_id=expected_tenant_id,
            expected_owner_id=expected_owner_id,
            category=category,
            status_summary_error=status_summary_error,
            distinct_referenced_files=distinct_referenced_files,
            total_partition_file_count=total_partition_file_count,
        )

        diagnostics_reconciliation.additional_properties = d
        return diagnostics_reconciliation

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
