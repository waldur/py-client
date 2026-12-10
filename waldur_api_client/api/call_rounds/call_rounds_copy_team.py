from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.round_team_copy_request import RoundTeamCopyRequest
from ...models.round_team_copy_result import RoundTeamCopyResult
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: RoundTeamCopyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/call-rounds/{uuid}/copy_team/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> RoundTeamCopyResult:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = RoundTeamCopyResult.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[RoundTeamCopyResult]:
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
    body: RoundTeamCopyRequest,
) -> Response[RoundTeamCopyResult]:
    """Copy another round's team to the round

     On a call whose team is per round: grant the round the panel members and reviewers of another round
    of the call, keeping those it has, and that round's panel chair and vice-chair where the round names
    none.

    Args:
        uuid (UUID):
        body (RoundTeamCopyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundTeamCopyResult]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RoundTeamCopyRequest,
) -> RoundTeamCopyResult:
    """Copy another round's team to the round

     On a call whose team is per round: grant the round the panel members and reviewers of another round
    of the call, keeping those it has, and that round's panel chair and vice-chair where the round names
    none.

    Args:
        uuid (UUID):
        body (RoundTeamCopyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundTeamCopyResult
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RoundTeamCopyRequest,
) -> Response[RoundTeamCopyResult]:
    """Copy another round's team to the round

     On a call whose team is per round: grant the round the panel members and reviewers of another round
    of the call, keeping those it has, and that round's panel chair and vice-chair where the round names
    none.

    Args:
        uuid (UUID):
        body (RoundTeamCopyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundTeamCopyResult]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RoundTeamCopyRequest,
) -> RoundTeamCopyResult:
    """Copy another round's team to the round

     On a call whose team is per round: grant the round the panel members and reviewers of another round
    of the call, keeping those it has, and that round's panel chair and vice-chair where the round names
    none.

    Args:
        uuid (UUID):
        body (RoundTeamCopyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundTeamCopyResult
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
