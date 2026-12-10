from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_identity_provider_replacement_report_login_placement import (
    SsoIdentityProviderReplacementReportLoginPlacement,
)
from ..models.sso_identity_provider_replacement_report_managed_by import (
    SsoIdentityProviderReplacementReportManagedBy,
)
from ..models.sso_identity_provider_replacement_report_mode import (
    SsoIdentityProviderReplacementReportMode,
)
from ..models.sso_identity_provider_replacement_report_old_provider_action import (
    SsoIdentityProviderReplacementReportOldProviderAction,
)
from ..models.sso_identity_provider_replacement_report_scope import (
    SsoIdentityProviderReplacementReportScope,
)
from ..models.sso_identity_provider_replacement_report_status import (
    SsoIdentityProviderReplacementReportStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_identity_provider import SsoIdentityProvider


T = TypeVar("T", bound="SsoIdentityProviderReplacementReport")


@_attrs_define
class SsoIdentityProviderReplacementReport:
    """What a provider replacement did, or would do in a dry run. The client secret is never returned. NE-2063.

    Attributes:
        mode (SsoIdentityProviderReplacementReportMode): create makes a new provider; reverse restores the provider this
            one replaced.
        old_provider_name (str):
        new_provider_name (str):
        old_provider_action (SsoIdentityProviderReplacementReportOldProviderAction):
        warnings (list[str]):
        dry_run (bool):
        applied (bool):
        aplos_tenant_id (str | Unset):
        scope (SsoIdentityProviderReplacementReportScope | Unset):
        tenant_locked (bool | Unset):
        display_name (str | Unset):
        login_placement (SsoIdentityProviderReplacementReportLoginPlacement | Unset):
        email_domains (list[str] | Unset):
        status (SsoIdentityProviderReplacementReportStatus | Unset):
        managed_by (SsoIdentityProviderReplacementReportManagedBy | Unset):
        azure_tenant_id (str | Unset):
        client_id (str | Unset):
        new_provider_record (SsoIdentityProvider | Unset): An SSO identity provider (NE-1991). Returned by the
            /v3/tenants/{tenant-id}/sso/identity-providers routes. The client secret is write-only and never returned.
            Fields are camelCase.
    """

    mode: SsoIdentityProviderReplacementReportMode
    old_provider_name: str
    new_provider_name: str
    old_provider_action: SsoIdentityProviderReplacementReportOldProviderAction
    warnings: list[str]
    dry_run: bool
    applied: bool
    aplos_tenant_id: str | Unset = UNSET
    scope: SsoIdentityProviderReplacementReportScope | Unset = UNSET
    tenant_locked: bool | Unset = UNSET
    display_name: str | Unset = UNSET
    login_placement: SsoIdentityProviderReplacementReportLoginPlacement | Unset = UNSET
    email_domains: list[str] | Unset = UNSET
    status: SsoIdentityProviderReplacementReportStatus | Unset = UNSET
    managed_by: SsoIdentityProviderReplacementReportManagedBy | Unset = UNSET
    azure_tenant_id: str | Unset = UNSET
    client_id: str | Unset = UNSET
    new_provider_record: SsoIdentityProvider | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        old_provider_name = self.old_provider_name

        new_provider_name = self.new_provider_name

        old_provider_action = self.old_provider_action.value

        warnings = self.warnings

        dry_run = self.dry_run

        applied = self.applied

        aplos_tenant_id = self.aplos_tenant_id

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        tenant_locked = self.tenant_locked

        display_name = self.display_name

        login_placement: str | Unset = UNSET
        if not isinstance(self.login_placement, Unset):
            login_placement = self.login_placement.value

        email_domains: list[str] | Unset = UNSET
        if not isinstance(self.email_domains, Unset):
            email_domains = self.email_domains

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        managed_by: str | Unset = UNSET
        if not isinstance(self.managed_by, Unset):
            managed_by = self.managed_by.value

        azure_tenant_id = self.azure_tenant_id

        client_id = self.client_id

        new_provider_record: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_provider_record, Unset):
            new_provider_record = self.new_provider_record.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
                "oldProviderName": old_provider_name,
                "newProviderName": new_provider_name,
                "oldProviderAction": old_provider_action,
                "warnings": warnings,
                "dryRun": dry_run,
                "applied": applied,
            }
        )
        if aplos_tenant_id is not UNSET:
            field_dict["aplosTenantId"] = aplos_tenant_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if tenant_locked is not UNSET:
            field_dict["tenantLocked"] = tenant_locked
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if login_placement is not UNSET:
            field_dict["loginPlacement"] = login_placement
        if email_domains is not UNSET:
            field_dict["emailDomains"] = email_domains
        if status is not UNSET:
            field_dict["status"] = status
        if managed_by is not UNSET:
            field_dict["managedBy"] = managed_by
        if azure_tenant_id is not UNSET:
            field_dict["azureTenantId"] = azure_tenant_id
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if new_provider_record is not UNSET:
            field_dict["newProviderRecord"] = new_provider_record

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_identity_provider import SsoIdentityProvider

        d = dict(src_dict)
        mode = SsoIdentityProviderReplacementReportMode(d.pop("mode"))

        old_provider_name = d.pop("oldProviderName")

        new_provider_name = d.pop("newProviderName")

        old_provider_action = SsoIdentityProviderReplacementReportOldProviderAction(
            d.pop("oldProviderAction")
        )

        warnings = cast(list[str], d.pop("warnings"))

        dry_run = d.pop("dryRun")

        applied = d.pop("applied")

        aplos_tenant_id = d.pop("aplosTenantId", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: SsoIdentityProviderReplacementReportScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = SsoIdentityProviderReplacementReportScope(_scope)

        tenant_locked = d.pop("tenantLocked", UNSET)

        display_name = d.pop("displayName", UNSET)

        _login_placement = d.pop("loginPlacement", UNSET)
        login_placement: SsoIdentityProviderReplacementReportLoginPlacement | Unset
        if isinstance(_login_placement, Unset):
            login_placement = UNSET
        else:
            login_placement = SsoIdentityProviderReplacementReportLoginPlacement(
                _login_placement
            )

        email_domains = cast(list[str], d.pop("emailDomains", UNSET))

        _status = d.pop("status", UNSET)
        status: SsoIdentityProviderReplacementReportStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SsoIdentityProviderReplacementReportStatus(_status)

        _managed_by = d.pop("managedBy", UNSET)
        managed_by: SsoIdentityProviderReplacementReportManagedBy | Unset
        if isinstance(_managed_by, Unset):
            managed_by = UNSET
        else:
            managed_by = SsoIdentityProviderReplacementReportManagedBy(_managed_by)

        azure_tenant_id = d.pop("azureTenantId", UNSET)

        client_id = d.pop("clientId", UNSET)

        _new_provider_record = d.pop("newProviderRecord", UNSET)
        new_provider_record: SsoIdentityProvider | Unset
        if isinstance(_new_provider_record, Unset):
            new_provider_record = UNSET
        else:
            new_provider_record = SsoIdentityProvider.from_dict(_new_provider_record)

        sso_identity_provider_replacement_report = cls(
            mode=mode,
            old_provider_name=old_provider_name,
            new_provider_name=new_provider_name,
            old_provider_action=old_provider_action,
            warnings=warnings,
            dry_run=dry_run,
            applied=applied,
            aplos_tenant_id=aplos_tenant_id,
            scope=scope,
            tenant_locked=tenant_locked,
            display_name=display_name,
            login_placement=login_placement,
            email_domains=email_domains,
            status=status,
            managed_by=managed_by,
            azure_tenant_id=azure_tenant_id,
            client_id=client_id,
            new_provider_record=new_provider_record,
        )

        sso_identity_provider_replacement_report.additional_properties = d
        return sso_identity_provider_replacement_report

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
