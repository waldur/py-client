from http import HTTPStatus
from io import BytesIO
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import File, Response


def _get_kwargs(
    uuid: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-proposals/{uuid}/pdf/",
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> File:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[File]:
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
) -> Response[File]:
    """Download the proposal as PDF

     The proposal as one document: the application, requested resources, team and attachment names, then
    the evaluation -- workflow steps, contributions, per-offering assessments, released reports, ranking
    and award. Each section holds exactly what the endpoint serving it returns to the caller, and is
    left out where that endpoint refuses them, so the applicant team, the call team and an evaluator
    each get their own view of the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
) -> File:
    """Download the proposal as PDF

     The proposal as one document: the application, requested resources, team and attachment names, then
    the evaluation -- workflow steps, contributions, per-offering assessments, released reports, ranking
    and award. Each section holds exactly what the endpoint serving it returns to the caller, and is
    left out where that endpoint refuses them, so the applicant team, the call team and an evaluator
    each get their own view of the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[File]:
    """Download the proposal as PDF

     The proposal as one document: the application, requested resources, team and attachment names, then
    the evaluation -- workflow steps, contributions, per-offering assessments, released reports, ranking
    and award. Each section holds exactly what the endpoint serving it returns to the caller, and is
    left out where that endpoint refuses them, so the applicant team, the call team and an evaluator
    each get their own view of the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
) -> File:
    """Download the proposal as PDF

     The proposal as one document: the application, requested resources, team and attachment names, then
    the evaluation -- workflow steps, contributions, per-offering assessments, released reports, ranking
    and award. Each section holds exactly what the endpoint serving it returns to the caller, and is
    left out where that endpoint refuses them, so the applicant team, the call team and an evaluator
    each get their own view of the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
        )
    ).parsed
