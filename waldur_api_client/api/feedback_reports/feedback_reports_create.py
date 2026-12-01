from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_report import FeedbackReport
from ...models.feedback_report_request import FeedbackReportRequest
from ...models.feedback_report_request_form import FeedbackReportRequestForm
from ...models.feedback_report_request_multipart import FeedbackReportRequestMultipart
from ...types import Response


def _get_kwargs(
    *,
    body: Union[
        FeedbackReportRequest,
        FeedbackReportRequestForm,
        FeedbackReportRequestMultipart,
    ],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/feedback-reports/",
    }

    if isinstance(body, FeedbackReportRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, FeedbackReportRequestForm):
        _kwargs["data"] = body.to_dict()

        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if isinstance(body, FeedbackReportRequestMultipart):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> FeedbackReport:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = FeedbackReport.from_dict(response.json())

        return response_201
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[FeedbackReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: Union[
        FeedbackReportRequest,
        FeedbackReportRequestForm,
        FeedbackReportRequestMultipart,
    ],
) -> Response[FeedbackReport]:
    """
    Args:
        body (FeedbackReportRequest):
        body (FeedbackReportRequestForm):
        body (FeedbackReportRequestMultipart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackReport]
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
    body: Union[
        FeedbackReportRequest,
        FeedbackReportRequestForm,
        FeedbackReportRequestMultipart,
    ],
) -> FeedbackReport:
    """
    Args:
        body (FeedbackReportRequest):
        body (FeedbackReportRequestForm):
        body (FeedbackReportRequestMultipart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackReport
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: Union[
        FeedbackReportRequest,
        FeedbackReportRequestForm,
        FeedbackReportRequestMultipart,
    ],
) -> Response[FeedbackReport]:
    """
    Args:
        body (FeedbackReportRequest):
        body (FeedbackReportRequestForm):
        body (FeedbackReportRequestMultipart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackReport]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: Union[
        FeedbackReportRequest,
        FeedbackReportRequestForm,
        FeedbackReportRequestMultipart,
    ],
) -> FeedbackReport:
    """
    Args:
        body (FeedbackReportRequest):
        body (FeedbackReportRequestForm):
        body (FeedbackReportRequestMultipart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackReport
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
