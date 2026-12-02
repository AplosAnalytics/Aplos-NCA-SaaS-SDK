from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.execution_output_item_output_type import ExecutionOutputItemOutputType
from ..models.execution_output_item_status import ExecutionOutputItemStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_output_item_file import ExecutionOutputItemFile


T = TypeVar("T", bound="ExecutionOutputItem")


@_attrs_define
class ExecutionOutputItem:
    """One generated plot or table of an execution (a "group"). It owns ALL of the files generated for it (image, csv,
    json, html, markdown, ...), each listed in `files`. Download a file with the platform file endpoint `GET
    /v3/tenants/{tenant-id}/users/{user-id}/files/{file-id}/download-url`, using the `fileId` listed on the item.
    Authored from the ExecutionOutputItem record as returned by the execution output items API (a test pins the exact
    field set).

        Attributes:
            id (str): Opaque record id (deterministic for execution + type + item). Use `itemId` to address the item in
                routes.
            execution_id (str): The execution that produced the item (the child phase execution for wrapper executions).
            output_type (ExecutionOutputItemOutputType):
            item_id (str): The plot or table id assigned by the engine; the `{item-id}` path segment.
            status (ExecutionOutputItemStatus): `completed` only when every file of the item was saved; a partial set is
                `failed`.
            files (list[ExecutionOutputItemFile]): Every file generated for the item. For a `failed` item, the files saved
                before the failure.
            title (None | str | Unset):
            item_type (None | str | Unset): The plot type (for plots), or `table`.
            error_message (None | str | Unset):
            error_code (None | str | Unset):
            retry_count (int | Unset):
            started_utc_ts (float | None | Unset):
            completed_utc_ts (float | None | Unset):
            created_utc_ts (float | None | Unset):
            modified_utc_ts (float | None | Unset):
            is_complete (bool | Unset): True when the item reached a terminal state (completed or failed).
            is_successful (bool | Unset):
            phase (None | str | Unset): Present only when the request used a wrapper execution id: the child phase that owns
                the item.
    """

    id: str
    execution_id: str
    output_type: ExecutionOutputItemOutputType
    item_id: str
    status: ExecutionOutputItemStatus
    files: list[ExecutionOutputItemFile]
    title: None | str | Unset = UNSET
    item_type: None | str | Unset = UNSET
    error_message: None | str | Unset = UNSET
    error_code: None | str | Unset = UNSET
    retry_count: int | Unset = UNSET
    started_utc_ts: float | None | Unset = UNSET
    completed_utc_ts: float | None | Unset = UNSET
    created_utc_ts: float | None | Unset = UNSET
    modified_utc_ts: float | None | Unset = UNSET
    is_complete: bool | Unset = UNSET
    is_successful: bool | Unset = UNSET
    phase: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        execution_id = self.execution_id

        output_type = self.output_type.value

        item_id = self.item_id

        status = self.status.value

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        item_type: None | str | Unset
        if isinstance(self.item_type, Unset):
            item_type = UNSET
        else:
            item_type = self.item_type

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        retry_count = self.retry_count

        started_utc_ts: float | None | Unset
        if isinstance(self.started_utc_ts, Unset):
            started_utc_ts = UNSET
        else:
            started_utc_ts = self.started_utc_ts

        completed_utc_ts: float | None | Unset
        if isinstance(self.completed_utc_ts, Unset):
            completed_utc_ts = UNSET
        else:
            completed_utc_ts = self.completed_utc_ts

        created_utc_ts: float | None | Unset
        if isinstance(self.created_utc_ts, Unset):
            created_utc_ts = UNSET
        else:
            created_utc_ts = self.created_utc_ts

        modified_utc_ts: float | None | Unset
        if isinstance(self.modified_utc_ts, Unset):
            modified_utc_ts = UNSET
        else:
            modified_utc_ts = self.modified_utc_ts

        is_complete = self.is_complete

        is_successful = self.is_successful

        phase: None | str | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "executionId": execution_id,
                "outputType": output_type,
                "itemId": item_id,
                "status": status,
                "files": files,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if item_type is not UNSET:
            field_dict["itemType"] = item_type
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if retry_count is not UNSET:
            field_dict["retryCount"] = retry_count
        if started_utc_ts is not UNSET:
            field_dict["startedUtcTs"] = started_utc_ts
        if completed_utc_ts is not UNSET:
            field_dict["completedUtcTs"] = completed_utc_ts
        if created_utc_ts is not UNSET:
            field_dict["createdUtcTs"] = created_utc_ts
        if modified_utc_ts is not UNSET:
            field_dict["modifiedUtcTs"] = modified_utc_ts
        if is_complete is not UNSET:
            field_dict["isComplete"] = is_complete
        if is_successful is not UNSET:
            field_dict["isSuccessful"] = is_successful
        if phase is not UNSET:
            field_dict["phase"] = phase

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.execution_output_item_file import ExecutionOutputItemFile

        d = dict(src_dict)
        id = d.pop("id")

        execution_id = d.pop("executionId")

        output_type = ExecutionOutputItemOutputType(d.pop("outputType"))

        item_id = d.pop("itemId")

        status = ExecutionOutputItemStatus(d.pop("status"))

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = ExecutionOutputItemFile.from_dict(files_item_data)

            files.append(files_item)

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_item_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_type = _parse_item_type(d.pop("itemType", UNSET))

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))

        retry_count = d.pop("retryCount", UNSET)

        def _parse_started_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        started_utc_ts = _parse_started_utc_ts(d.pop("startedUtcTs", UNSET))

        def _parse_completed_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        completed_utc_ts = _parse_completed_utc_ts(d.pop("completedUtcTs", UNSET))

        def _parse_created_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        created_utc_ts = _parse_created_utc_ts(d.pop("createdUtcTs", UNSET))

        def _parse_modified_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        modified_utc_ts = _parse_modified_utc_ts(d.pop("modifiedUtcTs", UNSET))

        is_complete = d.pop("isComplete", UNSET)

        is_successful = d.pop("isSuccessful", UNSET)

        def _parse_phase(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        execution_output_item = cls(
            id=id,
            execution_id=execution_id,
            output_type=output_type,
            item_id=item_id,
            status=status,
            files=files,
            title=title,
            item_type=item_type,
            error_message=error_message,
            error_code=error_code,
            retry_count=retry_count,
            started_utc_ts=started_utc_ts,
            completed_utc_ts=completed_utc_ts,
            created_utc_ts=created_utc_ts,
            modified_utc_ts=modified_utc_ts,
            is_complete=is_complete,
            is_successful=is_successful,
            phase=phase,
        )

        execution_output_item.additional_properties = d
        return execution_output_item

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
