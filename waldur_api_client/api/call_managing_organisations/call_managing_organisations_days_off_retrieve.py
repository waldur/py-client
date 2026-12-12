import datetime
from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organisation_days_off import OrganisationDaysOff
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    end: Union[Unset, datetime.date] = UNSET,
    include_weekends: Union[Unset, bool] = False,
    start: Union[Unset, datetime.date] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_end: Union[Unset, str] = UNSET
    if not isinstance(end, Unset):
        json_end = end.isoformat()
    params["end"] = json_end

    params["include_weekends"] = include_weekends

    json_start: Union[Unset, str] = UNSET
    if not isinstance(start, Unset):
        json_start = start.isoformat()
    params["start"] = json_start

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/call-managing-organisations/{uuid}/days-off/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> OrganisationDaysOff:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = OrganisationDaysOff.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[OrganisationDaysOff]:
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
    include_weekends: Union[Unset, bool] = False,
    start: Union[Unset, datetime.date] = UNSET,
) -> Response[OrganisationDaysOff]:
    """List the organization's days off

     The days the organization's working calendar does not work from start to end: its closures, the
    public holidays of its country and region less those it works, and, if asked, its weekend days. A
    call can add days of its own, which this list leaves out. For anyone who can see the organization.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        include_weekends (Union[Unset, bool]):  Default: False.
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganisationDaysOff]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        end=end,
        include_weekends=include_weekends,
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
    include_weekends: Union[Unset, bool] = False,
    start: Union[Unset, datetime.date] = UNSET,
) -> OrganisationDaysOff:
    """List the organization's days off

     The days the organization's working calendar does not work from start to end: its closures, the
    public holidays of its country and region less those it works, and, if asked, its weekend days. A
    call can add days of its own, which this list leaves out. For anyone who can see the organization.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        include_weekends (Union[Unset, bool]):  Default: False.
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganisationDaysOff
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        end=end,
        include_weekends=include_weekends,
        start=start,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    end: Union[Unset, datetime.date] = UNSET,
    include_weekends: Union[Unset, bool] = False,
    start: Union[Unset, datetime.date] = UNSET,
) -> Response[OrganisationDaysOff]:
    """List the organization's days off

     The days the organization's working calendar does not work from start to end: its closures, the
    public holidays of its country and region less those it works, and, if asked, its weekend days. A
    call can add days of its own, which this list leaves out. For anyone who can see the organization.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        include_weekends (Union[Unset, bool]):  Default: False.
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganisationDaysOff]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        end=end,
        include_weekends=include_weekends,
        start=start,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    end: Union[Unset, datetime.date] = UNSET,
    include_weekends: Union[Unset, bool] = False,
    start: Union[Unset, datetime.date] = UNSET,
) -> OrganisationDaysOff:
    """List the organization's days off

     The days the organization's working calendar does not work from start to end: its closures, the
    public holidays of its country and region less those it works, and, if asked, its weekend days. A
    call can add days of its own, which this list leaves out. For anyone who can see the organization.

    Args:
        uuid (UUID):
        end (Union[Unset, datetime.date]):
        include_weekends (Union[Unset, bool]):  Default: False.
        start (Union[Unset, datetime.date]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganisationDaysOff
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            end=end,
            include_weekends=include_weekends,
            start=start,
        )
    ).parsed
