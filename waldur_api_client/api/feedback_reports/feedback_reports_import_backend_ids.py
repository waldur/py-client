from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_report_backend_id_import_request import FeedbackReportBackendIdImportRequest
from ...models.feedback_report_backend_id_import_result import FeedbackReportBackendIdImportResult
from ...types import Response


def _get_kwargs(
    *,
    body: FeedbackReportBackendIdImportRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/feedback-reports/import_backend_ids/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> FeedbackReportBackendIdImportResult:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = FeedbackReportBackendIdImportResult.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[FeedbackReportBackendIdImportResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: FeedbackReportBackendIdImportRequest,
) -> Response[FeedbackReportBackendIdImportResult]:
    """Set vendor ticket ids from a list of rows. Each row gets a status: set, unchanged, conflict (the
    report has a different id), unknown (no such report) or invalid. A dry run changes nothing;
    otherwise set rows, and conflict rows with overwrite, are applied together.

    Args:
        body (FeedbackReportBackendIdImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackReportBackendIdImportResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: FeedbackReportBackendIdImportRequest,
) -> FeedbackReportBackendIdImportResult:
    """Set vendor ticket ids from a list of rows. Each row gets a status: set, unchanged, conflict (the
    report has a different id), unknown (no such report) or invalid. A dry run changes nothing;
    otherwise set rows, and conflict rows with overwrite, are applied together.

    Args:
        body (FeedbackReportBackendIdImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackReportBackendIdImportResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: FeedbackReportBackendIdImportRequest,
) -> Response[FeedbackReportBackendIdImportResult]:
    """Set vendor ticket ids from a list of rows. Each row gets a status: set, unchanged, conflict (the
    report has a different id), unknown (no such report) or invalid. A dry run changes nothing;
    otherwise set rows, and conflict rows with overwrite, are applied together.

    Args:
        body (FeedbackReportBackendIdImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackReportBackendIdImportResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: FeedbackReportBackendIdImportRequest,
) -> FeedbackReportBackendIdImportResult:
    """Set vendor ticket ids from a list of rows. Each row gets a status: set, unchanged, conflict (the
    report has a different id), unknown (no such report) or invalid. A dry run changes nothing;
    otherwise set rows, and conflict rows with overwrite, are applied together.

    Args:
        body (FeedbackReportBackendIdImportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackReportBackendIdImportResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
