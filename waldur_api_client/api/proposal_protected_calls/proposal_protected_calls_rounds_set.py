from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.protected_round import ProtectedRound
from ...models.protected_round_request import ProtectedRoundRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    body: ProtectedRoundRequest,
    count: Union[Unset, int] = 1,
    repeat: Union[Unset, bool] = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["count"] = count

    params["repeat"] = repeat

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/rounds/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> ProtectedRound:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ProtectedRound.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ProtectedRound]:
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
    body: ProtectedRoundRequest,
    count: Union[Unset, int] = 1,
    repeat: Union[Unset, bool] = False,
) -> Response[ProtectedRound]:
    """Create a round for a call.

    Args:
        uuid (UUID):
        count (Union[Unset, int]):  Default: 1.
        repeat (Union[Unset, bool]):  Default: False.
        body (ProtectedRoundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProtectedRound]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        count=count,
        repeat=repeat,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ProtectedRoundRequest,
    count: Union[Unset, int] = 1,
    repeat: Union[Unset, bool] = False,
) -> ProtectedRound:
    """Create a round for a call.

    Args:
        uuid (UUID):
        count (Union[Unset, int]):  Default: 1.
        repeat (Union[Unset, bool]):  Default: False.
        body (ProtectedRoundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProtectedRound
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        count=count,
        repeat=repeat,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ProtectedRoundRequest,
    count: Union[Unset, int] = 1,
    repeat: Union[Unset, bool] = False,
) -> Response[ProtectedRound]:
    """Create a round for a call.

    Args:
        uuid (UUID):
        count (Union[Unset, int]):  Default: 1.
        repeat (Union[Unset, bool]):  Default: False.
        body (ProtectedRoundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProtectedRound]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        count=count,
        repeat=repeat,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: ProtectedRoundRequest,
    count: Union[Unset, int] = 1,
    repeat: Union[Unset, bool] = False,
) -> ProtectedRound:
    """Create a round for a call.

    Args:
        uuid (UUID):
        count (Union[Unset, int]):  Default: 1.
        repeat (Union[Unset, bool]):  Default: False.
        body (ProtectedRoundRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProtectedRound
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            count=count,
            repeat=repeat,
        )
    ).parsed
