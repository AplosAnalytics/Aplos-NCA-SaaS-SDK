"""Shared plumbing for the AplosClient facade.

The facade wraps the generated (transport) client with:
- Cognito auth bootstrap -> AuthenticatedClient(token=...)
- envelope unwrapping (return the typed `data`, raise AplosApiError on error)
- session-scoped tenant_id / user_id auto-fill

See NE-1849-codegen-design.md.
"""

from __future__ import annotations

import json
import sys
from typing import Any, Callable, TypeVar

from aplos_nca_saas_sdk._generated import errors as _gen_errors
from aplos_nca_saas_sdk._generated.client import AuthenticatedClient
from aplos_nca_saas_sdk._generated.models.error_envelope import ErrorEnvelope
from aplos_nca_saas_sdk._generated.types import UNSET
from aplos_nca_saas_sdk.client.errors import AplosApiError

T = TypeVar("T")


def unwrap(result: Any) -> Any:
    """Convert a generated operation result into an ergonomic value.

    - If the result is an ``ErrorEnvelope``, raise ``AplosApiError``.
    - If the result is a success wrapper with a ``data`` attribute, return
      ``data`` (the typed entity or the list/pagination payload).
    - Otherwise return the result as-is (e.g. 204 -> None).
    """
    if result is None:
        return None

    if isinstance(result, ErrorEnvelope):
        err = result.error
        message = getattr(err, "message", None) or "API error"
        code = getattr(err, "code", None)
        details = getattr(err, "details", None)
        status = getattr(result, "status_code", None)
        raise AplosApiError(
            message=message, code=code, status_code=status, details=details
        )

    # Success envelope wrappers expose a `data` attribute.
    if hasattr(result, "data"):
        data = result.data
        return None if data is UNSET else data

    return result


def unwrap_raw_response(status_code: int, content: bytes) -> Any:
    """Unwrap a response the generated parser could not handle.

    - 2xx: return the envelope's ``data`` (as plain JSON), the whole JSON body
      when there is no envelope, or ``None`` for an empty body.
    - anything else: raise ``AplosApiError`` with the API's message and code
      when the body is our error envelope, otherwise with whatever message the
      body carries (e.g. API Gateway's ``{"message": ...}``).
    """
    body: Any = None
    if content:
        try:
            body = json.loads(content)
        except ValueError:
            body = content.decode("utf-8", errors="replace")

    if 200 <= status_code < 300:
        if isinstance(body, dict) and "data" in body:
            return body["data"]
        return body

    message = f"API request failed with HTTP {status_code}"
    code = None
    details = None
    if isinstance(body, dict):
        error = body.get("error")
        if isinstance(error, dict):
            message = error.get("message") or message
            code = error.get("code")
            details = error.get("details")
        elif body.get("message"):
            message = str(body["message"])
    elif isinstance(body, str) and body.strip():
        message = body.strip()[:500]
    raise AplosApiError(
        message=message, code=code, status_code=status_code, details=details
    )


class _DomainClient:
    """Base for domain namespaces (client.users, client.workflow, ...).

    Holds a reference back to the owning AplosClient so domain methods can
    reach the transport client and the session tenant/user ids.
    """

    def __init__(self, root: "AplosClientProtocol") -> None:
        self._root = root

    @property
    def _client(self) -> AuthenticatedClient:
        return self._root.transport

    @property
    def _tenant_id(self) -> str:
        return self._root.tenant_id

    @property
    def _user_id(self) -> str:
        return self._root.user_id

    def _call(self, op_sync: Callable[..., Any], /, **kwargs: Any) -> Any:
        """Invoke a generated operation and unwrap the result.

        ``op_sync`` is a generated module's ``sync`` function. The transport
        client is injected automatically; caller supplies path/query/body args.

        The request is built and sent with the generated module's own
        ``_get_kwargs`` so the generated parser can be tried first. The
        generated parser returns ``None`` for any status code the spec does not
        list (e.g. a 409, or a 200 where the spec says 201) and raises on bodies
        that are not our envelope (e.g. API Gateway's own 403). In both cases
        the raw response is used instead, so a success always returns its
        ``data`` and a failure always raises ``AplosApiError``.
        """
        module = sys.modules.get(getattr(op_sync, "__module__", ""))
        get_kwargs = getattr(module, "_get_kwargs", None)
        parse = getattr(module, "_parse_response", None)
        if get_kwargs is None or parse is None:
            # Not a generated operation module; call it as given.
            return self._call_sync(op_sync, **kwargs)

        response = self._client.get_httpx_client().request(**get_kwargs(**kwargs))
        try:
            parsed = parse(client=self._client, response=response)
        except _gen_errors.UnexpectedStatus:
            parsed = None
        except (KeyError, TypeError, ValueError, AttributeError):
            # Body did not match the spec's model for this status.
            parsed = None
        if parsed is not None:
            return unwrap(parsed)
        return unwrap_raw_response(response.status_code, response.content)

    def _call_sync(self, op_sync: Callable[..., Any], /, **kwargs: Any) -> Any:
        try:
            result = op_sync(client=self._client, **kwargs)
        except _gen_errors.UnexpectedStatus as exc:  # pragma: no cover - passthrough
            raise AplosApiError(
                message=f"Unexpected API status: {exc.status_code}",
                status_code=exc.status_code,
            ) from exc
        return unwrap(result)


class AplosClientProtocol:
    """Structural type the domain clients rely on (avoids a hard import cycle)."""

    transport: AuthenticatedClient
    tenant_id: str
    user_id: str
