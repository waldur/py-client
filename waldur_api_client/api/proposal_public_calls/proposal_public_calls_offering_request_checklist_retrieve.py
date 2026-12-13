from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.request_checklist_form import RequestChecklistForm
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
    *,
    include_all: Union[Unset, bool] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["include_all"] = include_all

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/proposal-public-calls/{uuid}/offerings/{obj_uuid}/request_checklist/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[Any, RequestChecklistForm]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = RequestChecklistForm.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = response.json()
        return response_400
    if response.status_code == 404:
        response_404 = response.json()
        return response_404
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, RequestChecklistForm]]:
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
    include_all: Union[Unset, bool] = UNSET,
) -> Response[Union[Any, RequestChecklistForm]]:
    """The questions an accepted offering of the call asks of each resource request, before any request
    exists: the shape of a request's checklist answer, with completion null and no existing answers.
    Open to whoever sees the call. 400 when the offering asks no questions; 404 for an offering that is
    not an accepted offering of an active or archived call.

    Args:
        uuid (str):
        obj_uuid (str):
        include_all (Union[Unset, bool]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, RequestChecklistForm]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        include_all=include_all,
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
    include_all: Union[Unset, bool] = UNSET,
) -> Union[Any, RequestChecklistForm]:
    """The questions an accepted offering of the call asks of each resource request, before any request
    exists: the shape of a request's checklist answer, with completion null and no existing answers.
    Open to whoever sees the call. 400 when the offering asks no questions; 404 for an offering that is
    not an accepted offering of an active or archived call.

    Args:
        uuid (str):
        obj_uuid (str):
        include_all (Union[Unset, bool]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, RequestChecklistForm]
    """

    return sync_detailed(
        uuid=uuid,
        obj_uuid=obj_uuid,
        client=client,
        include_all=include_all,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    include_all: Union[Unset, bool] = UNSET,
) -> Response[Union[Any, RequestChecklistForm]]:
    """The questions an accepted offering of the call asks of each resource request, before any request
    exists: the shape of a request's checklist answer, with completion null and no existing answers.
    Open to whoever sees the call. 400 when the offering asks no questions; 404 for an offering that is
    not an accepted offering of an active or archived call.

    Args:
        uuid (str):
        obj_uuid (str):
        include_all (Union[Unset, bool]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, RequestChecklistForm]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        include_all=include_all,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    include_all: Union[Unset, bool] = UNSET,
) -> Union[Any, RequestChecklistForm]:
    """The questions an accepted offering of the call asks of each resource request, before any request
    exists: the shape of a request's checklist answer, with completion null and no existing answers.
    Open to whoever sees the call. 400 when the offering asks no questions; 404 for an offering that is
    not an accepted offering of an active or archived call.

    Args:
        uuid (str):
        obj_uuid (str):
        include_all (Union[Unset, bool]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, RequestChecklistForm]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
            include_all=include_all,
        )
    ).parsed
