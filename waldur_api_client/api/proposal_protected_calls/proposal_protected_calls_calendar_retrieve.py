import datetime
from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call_calendar import CallCalendar
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    end: Union[Unset, datetime.date] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    start: Union[Unset, datetime.date] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_end: Union[Unset, str] = UNSET
    if not isinstance(end, Unset):
        json_end = end.isoformat()
    params["end"] = json_end

    json_round_uuid: Union[Unset, str] = UNSET
    if not isinstance(round_uuid, Unset):
        json_round_uuid = str(round_uuid)
    params["round_uuid"] = json_round_uuid

    json_start: Union[Unset, str] = UNSET
    if not isinstance(start, Unset):
        json_start = start.isoformat()
    params["start"] = json_start

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-protected-calls/{uuid}/calendar/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> CallCalendar:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CallCalendar.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[CallCalendar]:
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
    end: Union[Unset, datetime.date] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    start: Union[Unset, datetime.date] = UNSET,
) -> Response[CallCalendar]:
    """The call's calendar

     The call's dates in a range of days, of all its rounds or one: each round's opening, cut-off and
    decision date, and each evaluation step's planned window up to its due date, read off the rounds'
    schedules; plus the non-working days of the call's calendar in the range. A month by default; at
    most 400 days. For those who configure the call, staff and support.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        round_uuid (Union[Unset, UUID]):
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallCalendar]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        end=end,
        round_uuid=round_uuid,
        start=start,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    end: Union[Unset, datetime.date] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    start: Union[Unset, datetime.date] = UNSET,
) -> CallCalendar:
    """The call's calendar

     The call's dates in a range of days, of all its rounds or one: each round's opening, cut-off and
    decision date, and each evaluation step's planned window up to its due date, read off the rounds'
    schedules; plus the non-working days of the call's calendar in the range. A month by default; at
    most 400 days. For those who configure the call, staff and support.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        round_uuid (Union[Unset, UUID]):
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallCalendar
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        end=end,
        round_uuid=round_uuid,
        start=start,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    end: Union[Unset, datetime.date] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    start: Union[Unset, datetime.date] = UNSET,
) -> Response[CallCalendar]:
    """The call's calendar

     The call's dates in a range of days, of all its rounds or one: each round's opening, cut-off and
    decision date, and each evaluation step's planned window up to its due date, read off the rounds'
    schedules; plus the non-working days of the call's calendar in the range. A month by default; at
    most 400 days. For those who configure the call, staff and support.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        round_uuid (Union[Unset, UUID]):
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallCalendar]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        end=end,
        round_uuid=round_uuid,
        start=start,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    end: Union[Unset, datetime.date] = UNSET,
    round_uuid: Union[Unset, UUID] = UNSET,
    start: Union[Unset, datetime.date] = UNSET,
) -> CallCalendar:
    """The call's calendar

     The call's dates in a range of days, of all its rounds or one: each round's opening, cut-off and
    decision date, and each evaluation step's planned window up to its due date, read off the rounds'
    schedules; plus the non-working days of the call's calendar in the range. A month by default; at
    most 400 days. For those who configure the call, staff and support.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        round_uuid (Union[Unset, UUID]):
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallCalendar
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            end=end,
            round_uuid=round_uuid,
            start=start,
        )
    ).parsed
