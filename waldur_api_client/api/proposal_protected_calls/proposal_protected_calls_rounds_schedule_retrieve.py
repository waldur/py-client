from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.round_schedule import RoundSchedule
from ...types import Response


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/schedule/",
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> RoundSchedule:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = RoundSchedule.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[RoundSchedule]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
) -> Response[RoundSchedule]:
    """The round's step schedule: for every evaluation step its planned start and due date, where the date
    comes from (the round's fixed due date, the round's duration, or the call's duration), warnings, and
    the deadlines of proposals at the step the schedule would now set differently. Durations count on
    the working calendar of the call's managing organization. For those who configure the call, staff
    and support.

    Args:
        uuid (str):
        obj_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundSchedule]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
) -> RoundSchedule:
    """The round's step schedule: for every evaluation step its planned start and due date, where the date
    comes from (the round's fixed due date, the round's duration, or the call's duration), warnings, and
    the deadlines of proposals at the step the schedule would now set differently. Durations count on
    the working calendar of the call's managing organization. For those who configure the call, staff
    and support.

    Args:
        uuid (str):
        obj_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundSchedule
    """

    return sync_detailed(
        uuid=uuid,
        obj_uuid=obj_uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
) -> Response[RoundSchedule]:
    """The round's step schedule: for every evaluation step its planned start and due date, where the date
    comes from (the round's fixed due date, the round's duration, or the call's duration), warnings, and
    the deadlines of proposals at the step the schedule would now set differently. Durations count on
    the working calendar of the call's managing organization. For those who configure the call, staff
    and support.

    Args:
        uuid (str):
        obj_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RoundSchedule]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
) -> RoundSchedule:
    """The round's step schedule: for every evaluation step its planned start and due date, where the date
    comes from (the round's fixed due date, the round's duration, or the call's duration), warnings, and
    the deadlines of proposals at the step the schedule would now set differently. Durations count on
    the working calendar of the call's managing organization. For those who configure the call, staff
    and support.

    Args:
        uuid (str):
        obj_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RoundSchedule
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
        )
    ).parsed
