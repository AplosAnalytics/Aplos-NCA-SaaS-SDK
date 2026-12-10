from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.sso_identity_provider_replace_request_old_provider import (
    SsoIdentityProviderReplaceRequestOldProvider,
)
from ..models.sso_identity_provider_replace_request_scope import (
    SsoIdentityProviderReplaceRequestScope,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoIdentityProviderReplaceRequest")


@_attrs_define
class SsoIdentityProviderReplaceRequest:
    """Re-create an identity provider under a new name (provider names cannot be changed). The new provider gets the old
    one's Azure directory, client id, client secret, owner, placement, email domains and status. When the new name is
    the provider this one replaced, that provider is restored instead (round trip). NE-2063.

        Attributes:
            new_provider_name (str): The new provider name: 'AzureAD-' followed by up to 24 letters, digits or inner
                hyphens. Must not be in use, unless it is the provider this one replaced.
            old_provider (SsoIdentityProviderReplaceRequestOldProvider | Unset): disable keeps the old provider in Cognito
                but off the login page and the app client, marked replacedBy. delete removes it; refused while the deployment
                still defines it. Default: SsoIdentityProviderReplaceRequestOldProvider.DISABLE.
            scope (SsoIdentityProviderReplaceRequestScope | Unset): tenant locks the provider to its tenant's users;
                platform does not. Default: the current scope.
            aplos_tenant_id (str | Unset): Aplos tenant that owns the new provider. Default: the current owner.
            display_name (str | Unset): Sign-in button label. Default: the current label.
            dry_run (bool | Unset): true returns the plan without changing anything. Default: True.
    """

    new_provider_name: str
    old_provider: SsoIdentityProviderReplaceRequestOldProvider | Unset = (
        SsoIdentityProviderReplaceRequestOldProvider.DISABLE
    )
    scope: SsoIdentityProviderReplaceRequestScope | Unset = UNSET
    aplos_tenant_id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    dry_run: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        new_provider_name = self.new_provider_name

        old_provider: str | Unset = UNSET
        if not isinstance(self.old_provider, Unset):
            old_provider = self.old_provider.value

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        aplos_tenant_id = self.aplos_tenant_id

        display_name = self.display_name

        dry_run = self.dry_run

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "newProviderName": new_provider_name,
            }
        )
        if old_provider is not UNSET:
            field_dict["oldProvider"] = old_provider
        if scope is not UNSET:
            field_dict["scope"] = scope
        if aplos_tenant_id is not UNSET:
            field_dict["aplosTenantId"] = aplos_tenant_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        new_provider_name = d.pop("newProviderName")

        _old_provider = d.pop("oldProvider", UNSET)
        old_provider: SsoIdentityProviderReplaceRequestOldProvider | Unset
        if isinstance(_old_provider, Unset):
            old_provider = UNSET
        else:
            old_provider = SsoIdentityProviderReplaceRequestOldProvider(_old_provider)

        _scope = d.pop("scope", UNSET)
        scope: SsoIdentityProviderReplaceRequestScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = SsoIdentityProviderReplaceRequestScope(_scope)

        aplos_tenant_id = d.pop("aplosTenantId", UNSET)

        display_name = d.pop("displayName", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        sso_identity_provider_replace_request = cls(
            new_provider_name=new_provider_name,
            old_provider=old_provider,
            scope=scope,
            aplos_tenant_id=aplos_tenant_id,
            display_name=display_name,
            dry_run=dry_run,
        )

        return sso_identity_provider_replace_request
