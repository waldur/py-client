from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.feedback_audience_check import FeedbackAudienceCheck
from ...types import UNSET, Response


def _get_kwargs(
    uuid: UUID,
    *,
    user_uuid: UUID,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/feedback-collectors/{uuid}/check_user/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> FeedbackAudienceCheck:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = FeedbackAudienceCheck.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[FeedbackAudienceCheck]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    user_uuid: UUID,
) -> Response[FeedbackAudienceCheck]:
    """
    Args:
        uuid (UUID):
        user_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackAudienceCheck]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    user_uuid: UUID,
) -> FeedbackAudienceCheck:
    """
    Args:
        uuid (UUID):
        user_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackAudienceCheck
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    user_uuid: UUID,
) -> Response[FeedbackAudienceCheck]:
    """
    Args:
        uuid (UUID):
        user_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeedbackAudienceCheck]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    user_uuid: UUID,
) -> FeedbackAudienceCheck:
    """
    Args:
        uuid (UUID):
        user_uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeedbackAudienceCheck
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            user_uuid=user_uuid,
        )
    ).parsed
