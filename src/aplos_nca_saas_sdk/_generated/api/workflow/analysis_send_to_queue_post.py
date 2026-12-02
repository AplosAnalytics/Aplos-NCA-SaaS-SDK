from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analysis_queue_request import AnalysisQueueRequest
from ...models.analysis_send_to_queue_post_response_201 import (
    AnalysisSendToQueuePostResponse201,
)
from ...models.error_envelope import ErrorEnvelope
from ...types import Response


def _get_kwargs(
    tenant_id: str,
    user_id: str,
    *,
    body: AnalysisQueueRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/tenants/{tenant_id}/users/{user_id}/analysis/queue".format(
            tenant_id=quote(str(tenant_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalysisSendToQueuePostResponse201 | ErrorEnvelope | None:
    if response.status_code == 201:
        response_201 = AnalysisSendToQueuePostResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorEnvelope.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorEnvelope.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorEnvelope.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorEnvelope.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorEnvelope.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalysisSendToQueuePostResponse201 | ErrorEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tenant_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient,
    body: AnalysisQueueRequest,
) -> Response[AnalysisSendToQueuePostResponse201 | ErrorEnvelope]:
    """Analysis Workflow: WorkflowBuilderQueueHandler - Sends analysis to admission queue for throttle
    evaluation and routing.

    Args:
        tenant_id (str):
        user_id (str):
        body (AnalysisQueueRequest): Request body to queue a workflow for processing. The body
            carries an entry point plus exactly one workflow-config block that determines the workflow
            type: `calculation` (NCA analysis), `data_cleaning`, `custom_calculations`,
            `custom_plots`, `custom_tables`, or `custom_reports`. The entry point is `fileId` for a
            fresh file-based run (analysis, data-cleaning) or `parentExecutionId` for a run that
            chains off a prior execution. The custom_calculations step may additionally take the
            optional rule-backed sibling sets `pk_fit_results_calculations` and
            `pk_fit_prediction_calculations` (`pkFitResultsCalculations` /
            `pkFitPredictionCalculations` on the wire); any combination of the three is valid. See the
            named examples for a full body per workflow type. Fields are intentionally open
            (additionalProperties) because the config blocks evolve independently of this envelope;
            block schemas are code-driven from each owning module's Block_Schema_Export, falling back
            to a loose object where a module has not yet published one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalysisSendToQueuePostResponse201 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient,
    body: AnalysisQueueRequest,
) -> AnalysisSendToQueuePostResponse201 | ErrorEnvelope | None:
    """Analysis Workflow: WorkflowBuilderQueueHandler - Sends analysis to admission queue for throttle
    evaluation and routing.

    Args:
        tenant_id (str):
        user_id (str):
        body (AnalysisQueueRequest): Request body to queue a workflow for processing. The body
            carries an entry point plus exactly one workflow-config block that determines the workflow
            type: `calculation` (NCA analysis), `data_cleaning`, `custom_calculations`,
            `custom_plots`, `custom_tables`, or `custom_reports`. The entry point is `fileId` for a
            fresh file-based run (analysis, data-cleaning) or `parentExecutionId` for a run that
            chains off a prior execution. The custom_calculations step may additionally take the
            optional rule-backed sibling sets `pk_fit_results_calculations` and
            `pk_fit_prediction_calculations` (`pkFitResultsCalculations` /
            `pkFitPredictionCalculations` on the wire); any combination of the three is valid. See the
            named examples for a full body per workflow type. Fields are intentionally open
            (additionalProperties) because the config blocks evolve independently of this envelope;
            block schemas are code-driven from each owning module's Block_Schema_Export, falling back
            to a loose object where a module has not yet published one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalysisSendToQueuePostResponse201 | ErrorEnvelope
    """

    return sync_detailed(
        tenant_id=tenant_id,
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    tenant_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient,
    body: AnalysisQueueRequest,
) -> Response[AnalysisSendToQueuePostResponse201 | ErrorEnvelope]:
    """Analysis Workflow: WorkflowBuilderQueueHandler - Sends analysis to admission queue for throttle
    evaluation and routing.

    Args:
        tenant_id (str):
        user_id (str):
        body (AnalysisQueueRequest): Request body to queue a workflow for processing. The body
            carries an entry point plus exactly one workflow-config block that determines the workflow
            type: `calculation` (NCA analysis), `data_cleaning`, `custom_calculations`,
            `custom_plots`, `custom_tables`, or `custom_reports`. The entry point is `fileId` for a
            fresh file-based run (analysis, data-cleaning) or `parentExecutionId` for a run that
            chains off a prior execution. The custom_calculations step may additionally take the
            optional rule-backed sibling sets `pk_fit_results_calculations` and
            `pk_fit_prediction_calculations` (`pkFitResultsCalculations` /
            `pkFitPredictionCalculations` on the wire); any combination of the three is valid. See the
            named examples for a full body per workflow type. Fields are intentionally open
            (additionalProperties) because the config blocks evolve independently of this envelope;
            block schemas are code-driven from each owning module's Block_Schema_Export, falling back
            to a loose object where a module has not yet published one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalysisSendToQueuePostResponse201 | ErrorEnvelope]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient,
    body: AnalysisQueueRequest,
) -> AnalysisSendToQueuePostResponse201 | ErrorEnvelope | None:
    """Analysis Workflow: WorkflowBuilderQueueHandler - Sends analysis to admission queue for throttle
    evaluation and routing.

    Args:
        tenant_id (str):
        user_id (str):
        body (AnalysisQueueRequest): Request body to queue a workflow for processing. The body
            carries an entry point plus exactly one workflow-config block that determines the workflow
            type: `calculation` (NCA analysis), `data_cleaning`, `custom_calculations`,
            `custom_plots`, `custom_tables`, or `custom_reports`. The entry point is `fileId` for a
            fresh file-based run (analysis, data-cleaning) or `parentExecutionId` for a run that
            chains off a prior execution. The custom_calculations step may additionally take the
            optional rule-backed sibling sets `pk_fit_results_calculations` and
            `pk_fit_prediction_calculations` (`pkFitResultsCalculations` /
            `pkFitPredictionCalculations` on the wire); any combination of the three is valid. See the
            named examples for a full body per workflow type. Fields are intentionally open
            (additionalProperties) because the config blocks evolve independently of this envelope;
            block schemas are code-driven from each owning module's Block_Schema_Export, falling back
            to a loose object where a module has not yet published one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalysisSendToQueuePostResponse201 | ErrorEnvelope
    """

    return (
        await asyncio_detailed(
            tenant_id=tenant_id,
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
