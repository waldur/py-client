from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dedicated_user_token_created import DedicatedUserTokenCreated
from ...models.reauthentication_challenge import ReauthenticationChallenge
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_reauthentication_grant, Unset):
        headers["X-Reauthentication-Grant"] = x_reauthentication_grant

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/service-account-tokens/{uuid}/rotate/",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[DedicatedUserTokenCreated, ReauthenticationChallenge]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = DedicatedUserTokenCreated.from_dict(response.json())

        return response_201
    if response.status_code == 401:
        response_401 = ReauthenticationChallenge.from_dict(response.json())

        return response_401
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[DedicatedUserTokenCreated, ReauthenticationChallenge]]:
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
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Response[Union[DedicatedUserTokenCreated, ReauthenticationChallenge]]:
    """Rotate a service account's token

     Revoke the token and issue a new one for the same service account,
    with the same scopes, bindings, networks and expiry.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DedicatedUserTokenCreated, ReauthenticationChallenge]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_reauthentication_grant=x_reauthentication_grant,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Union[DedicatedUserTokenCreated, ReauthenticationChallenge]:
    """Rotate a service account's token

     Revoke the token and issue a new one for the same service account,
    with the same scopes, bindings, networks and expiry.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DedicatedUserTokenCreated, ReauthenticationChallenge]
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        x_reauthentication_grant=x_reauthentication_grant,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Response[Union[DedicatedUserTokenCreated, ReauthenticationChallenge]]:
    """Rotate a service account's token

     Revoke the token and issue a new one for the same service account,
    with the same scopes, bindings, networks and expiry.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DedicatedUserTokenCreated, ReauthenticationChallenge]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_reauthentication_grant=x_reauthentication_grant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Union[DedicatedUserTokenCreated, ReauthenticationChallenge]:
    """Rotate a service account's token

     Revoke the token and issue a new one for the same service account,
    with the same scopes, bindings, networks and expiry.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DedicatedUserTokenCreated, ReauthenticationChallenge]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_reauthentication_grant=x_reauthentication_grant,
        )
    ).parsed
