from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.run_administrative_checks_response import RunAdministrativeChecksResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/run_administrative_checks/",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> RunAdministrativeChecksResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = RunAdministrativeChecksResponse.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[RunAdministrativeChecksResponse]:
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
) -> Response[RunAdministrativeChecksResponse]:
    """Run the proposal's automatic administrative checks again

     Run the automatic administrative checks the call configures on a submitted proposal now, replacing
    their stored results, e.g. after a team member updated their profile. Returns the results to whoever
    reads them (as administrative-checks does), null to anyone else. For the call's managers; they never
    change the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RunAdministrativeChecksResponse]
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
) -> RunAdministrativeChecksResponse:
    """Run the proposal's automatic administrative checks again

     Run the automatic administrative checks the call configures on a submitted proposal now, replacing
    their stored results, e.g. after a team member updated their profile. Returns the results to whoever
    reads them (as administrative-checks does), null to anyone else. For the call's managers; they never
    change the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RunAdministrativeChecksResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[RunAdministrativeChecksResponse]:
    """Run the proposal's automatic administrative checks again

     Run the automatic administrative checks the call configures on a submitted proposal now, replacing
    their stored results, e.g. after a team member updated their profile. Returns the results to whoever
    reads them (as administrative-checks does), null to anyone else. For the call's managers; they never
    change the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RunAdministrativeChecksResponse]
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
) -> RunAdministrativeChecksResponse:
    """Run the proposal's automatic administrative checks again

     Run the automatic administrative checks the call configures on a submitted proposal now, replacing
    their stored results, e.g. after a team member updated their profile. Returns the results to whoever
    reads them (as administrative-checks does), null to anyone else. For the call's managers; they never
    change the proposal.

    Args:
        uuid (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RunAdministrativeChecksResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
        )
    ).parsed
