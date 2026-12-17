from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.infosystem_capacity import InfosystemCapacity
from ...types import UNSET, Response


def _get_kwargs(
    uuid: UUID,
    *,
    category: UUID,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_category = str(category)
    params["category"] = json_category

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/infosystems/{uuid}/capacity/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> InfosystemCapacity:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = InfosystemCapacity.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[InfosystemCapacity]:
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
    category: UUID,
) -> Response[InfosystemCapacity]:
    """What the infosystem runs on today, to start a capacity forecast
    from: each environment the caller may see, with the limits of the
    live resources bound to its components in a category, summed by the
    category's component types.

    Args:
        uuid (UUID):
        category (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InfosystemCapacity]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        category=category,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    category: UUID,
) -> InfosystemCapacity:
    """What the infosystem runs on today, to start a capacity forecast
    from: each environment the caller may see, with the limits of the
    live resources bound to its components in a category, summed by the
    category's component types.

    Args:
        uuid (UUID):
        category (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InfosystemCapacity
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        category=category,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    category: UUID,
) -> Response[InfosystemCapacity]:
    """What the infosystem runs on today, to start a capacity forecast
    from: each environment the caller may see, with the limits of the
    live resources bound to its components in a category, summed by the
    category's component types.

    Args:
        uuid (UUID):
        category (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InfosystemCapacity]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        category=category,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    category: UUID,
) -> InfosystemCapacity:
    """What the infosystem runs on today, to start a capacity forecast
    from: each environment the caller may see, with the limits of the
    live resources bound to its components in a category, summed by the
    category's component types.

    Args:
        uuid (UUID):
        category (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InfosystemCapacity
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            category=category,
        )
    ).parsed
