from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.calendar_feed_created import CalendarFeedCreated
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/proposal-calendar-feed/",
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> CalendarFeedCreated:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = CalendarFeedCreated.from_dict(response.json())

        return response_201
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[CalendarFeedCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CalendarFeedCreated]:
    """Make the caller's calendar feed

     Make the caller's iCal feed and return its address, this once: only a hash of its token is kept. An
    earlier feed's address stops working. The feed lists the deadlines and meetings of the calls the
    caller manages or takes part in, as panel member, reviewer, panel chair or holder of a proposal
    role; nothing of any proposal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CalendarFeedCreated]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> CalendarFeedCreated:
    """Make the caller's calendar feed

     Make the caller's iCal feed and return its address, this once: only a hash of its token is kept. An
    earlier feed's address stops working. The feed lists the deadlines and meetings of the calls the
    caller manages or takes part in, as panel member, reviewer, panel chair or holder of a proposal
    role; nothing of any proposal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CalendarFeedCreated
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CalendarFeedCreated]:
    """Make the caller's calendar feed

     Make the caller's iCal feed and return its address, this once: only a hash of its token is kept. An
    earlier feed's address stops working. The feed lists the deadlines and meetings of the calls the
    caller manages or takes part in, as panel member, reviewer, panel chair or holder of a proposal
    role; nothing of any proposal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CalendarFeedCreated]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> CalendarFeedCreated:
    """Make the caller's calendar feed

     Make the caller's iCal feed and return its address, this once: only a hash of its token is kept. An
    earlier feed's address stops working. The feed lists the deadlines and meetings of the calls the
    caller manages or takes part in, as panel member, reviewer, panel chair or holder of a proposal
    role; nothing of any proposal.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CalendarFeedCreated
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
