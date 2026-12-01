from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_audience_draft_request import FeedbackAudienceDraftRequest
from ...models.feedback_audience_preview import FeedbackAudiencePreview
from ...types import Response


def _get_kwargs(
    *,
    body: FeedbackAudienceDraftRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/feedback-collectors/audience_preview/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> FeedbackAudiencePreview:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = FeedbackAudiencePreview.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[FeedbackAudiencePreview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: FeedbackAudienceDraftRequest,
) -> Response[FeedbackAudiencePreview]:
    """Who rules being edited would reach, for collectors and surveys alike, before they are saved.

    Args:
        body (FeedbackAudienceDraftRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackAudiencePreview]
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
    body: FeedbackAudienceDraftRequest,
) -> FeedbackAudiencePreview:
    """Who rules being edited would reach, for collectors and surveys alike, before they are saved.

    Args:
        body (FeedbackAudienceDraftRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackAudiencePreview
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: FeedbackAudienceDraftRequest,
) -> Response[FeedbackAudiencePreview]:
    """Who rules being edited would reach, for collectors and surveys alike, before they are saved.

    Args:
        body (FeedbackAudienceDraftRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackAudiencePreview]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: FeedbackAudienceDraftRequest,
) -> FeedbackAudiencePreview:
    """Who rules being edited would reach, for collectors and surveys alike, before they are saved.

    Args:
        body (FeedbackAudienceDraftRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackAudiencePreview
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
