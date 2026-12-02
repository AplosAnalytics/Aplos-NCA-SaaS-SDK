from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.plot_theme_ownership_level import PlotThemeOwnershipLevel
from ..models.plot_theme_status import PlotThemeStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plot_theme_configuration import PlotThemeConfiguration
    from ..models.plot_theme_metadata_type_0 import PlotThemeMetadataType0


T = TypeVar("T", bound="PlotTheme")


@_attrs_define
class PlotTheme:
    """A plot theme: a named, scoped styling configuration used when generating custom plots. Themes are owned at the
    system, tenant, or user level and referenced from a plot's `theme` property by id. The nested styling
    `configuration` is validated by a CDN-hosted plot-theme schema and is intentionally open here. Fields are returned
    in camelCase.

        Attributes:
            id (str): Theme id (referenced from a plot's `theme` property).
            tenant_id (str):
            name (str):
            ownership_level (PlotThemeOwnershipLevel): Scope of the theme: system (cross-tenant), tenant (org-wide), or user
                (private).
            user_id (str | Unset): Creating user.
            owner_id (str | Unset): Resource owner; defaults to userId when unset.
            description (None | str | Unset):
            status (PlotThemeStatus | Unset):  Example: active.
            configuration (PlotThemeConfiguration | Unset): The plotnine styling configuration
                (text/axis/grid/legend/background/facet/figure options, optionally layered over a base preset such as 'bw',
                'dark', or 'classic'). Shape is defined by the versioned CDN plot-theme schema.
            version (float | None | Unset):
            metadata (None | PlotThemeMetadataType0 | Unset):
            created_utc_ts (float | None | Unset):
            modified_utc_ts (float | None | Unset):
            deleted_utc_ts (float | None | Unset):
    """

    id: str
    tenant_id: str
    name: str
    ownership_level: PlotThemeOwnershipLevel
    user_id: str | Unset = UNSET
    owner_id: str | Unset = UNSET
    description: None | str | Unset = UNSET
    status: PlotThemeStatus | Unset = UNSET
    configuration: PlotThemeConfiguration | Unset = UNSET
    version: float | None | Unset = UNSET
    metadata: None | PlotThemeMetadataType0 | Unset = UNSET
    created_utc_ts: float | None | Unset = UNSET
    modified_utc_ts: float | None | Unset = UNSET
    deleted_utc_ts: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.plot_theme_metadata_type_0 import PlotThemeMetadataType0

        id = self.id

        tenant_id = self.tenant_id

        name = self.name

        ownership_level = self.ownership_level.value

        user_id = self.user_id

        owner_id = self.owner_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        version: float | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, PlotThemeMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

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

        deleted_utc_ts: float | None | Unset
        if isinstance(self.deleted_utc_ts, Unset):
            deleted_utc_ts = UNSET
        else:
            deleted_utc_ts = self.deleted_utc_ts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "tenantId": tenant_id,
                "name": name,
                "ownershipLevel": ownership_level,
            }
        )
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if description is not UNSET:
            field_dict["description"] = description
        if status is not UNSET:
            field_dict["status"] = status
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if version is not UNSET:
            field_dict["version"] = version
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if created_utc_ts is not UNSET:
            field_dict["createdUtcTs"] = created_utc_ts
        if modified_utc_ts is not UNSET:
            field_dict["modifiedUtcTs"] = modified_utc_ts
        if deleted_utc_ts is not UNSET:
            field_dict["deletedUtcTs"] = deleted_utc_ts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.plot_theme_configuration import PlotThemeConfiguration
        from ..models.plot_theme_metadata_type_0 import PlotThemeMetadataType0

        d = dict(src_dict)
        id = d.pop("id")

        tenant_id = d.pop("tenantId")

        name = d.pop("name")

        ownership_level = PlotThemeOwnershipLevel(d.pop("ownershipLevel"))

        user_id = d.pop("userId", UNSET)

        owner_id = d.pop("ownerId", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _status = d.pop("status", UNSET)
        status: PlotThemeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PlotThemeStatus(_status)

        _configuration = d.pop("configuration", UNSET)
        configuration: PlotThemeConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = PlotThemeConfiguration.from_dict(_configuration)

        def _parse_version(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_metadata(data: object) -> None | PlotThemeMetadataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = PlotThemeMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlotThemeMetadataType0 | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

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

        def _parse_deleted_utc_ts(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deleted_utc_ts = _parse_deleted_utc_ts(d.pop("deletedUtcTs", UNSET))

        plot_theme = cls(
            id=id,
            tenant_id=tenant_id,
            name=name,
            ownership_level=ownership_level,
            user_id=user_id,
            owner_id=owner_id,
            description=description,
            status=status,
            configuration=configuration,
            version=version,
            metadata=metadata,
            created_utc_ts=created_utc_ts,
            modified_utc_ts=modified_utc_ts,
            deleted_utc_ts=deleted_utc_ts,
        )

        plot_theme.additional_properties = d
        return plot_theme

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
