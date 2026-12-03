from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dedicated_user_target_request import DedicatedUserTargetRequest
from ...models.reauthentication_challenge import ReauthenticationChallenge
from ...models.service_account_token import ServiceAccountToken
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    body: DedicatedUserTargetRequest,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_reauthentication_grant, Unset):
        headers["X-Reauthentication-Grant"] = x_reauthentication_grant

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/service-account-tokens/{uuid}/add_target/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[ReauthenticationChallenge, ServiceAccountToken]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ServiceAccountToken.from_dict(response.json())

        return response_200
    if response.status_code == 401:
        response_401 = ReauthenticationChallenge.from_dict(response.json())

        return response_401
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[ReauthenticationChallenge, ServiceAccountToken]]:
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
    body: DedicatedUserTargetRequest,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Response[Union[ReauthenticationChallenge, ServiceAccountToken]]:
    """Let a service account's token serve another target

     Give the service account the template's role on the target (an
    offering's manager, for a site agent) and bind its token there too.
    The secret does not change. The template's required scopes, and those
    of every optional feature the token carries, must be granted there; it
    widens the token, so it needs re-authentication.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ReauthenticationChallenge, ServiceAccountToken]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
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
    body: DedicatedUserTargetRequest,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Union[ReauthenticationChallenge, ServiceAccountToken]:
    """Let a service account's token serve another target

     Give the service account the template's role on the target (an
    offering's manager, for a site agent) and bind its token there too.
    The secret does not change. The template's required scopes, and those
    of every optional feature the token carries, must be granted there; it
    widens the token, so it needs re-authentication.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ReauthenticationChallenge, ServiceAccountToken]
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        x_reauthentication_grant=x_reauthentication_grant,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: DedicatedUserTargetRequest,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Response[Union[ReauthenticationChallenge, ServiceAccountToken]]:
    """Let a service account's token serve another target

     Give the service account the template's role on the target (an
    offering's manager, for a site agent) and bind its token there too.
    The secret does not change. The template's required scopes, and those
    of every optional feature the token carries, must be granted there; it
    widens the token, so it needs re-authentication.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ReauthenticationChallenge, ServiceAccountToken]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        x_reauthentication_grant=x_reauthentication_grant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: DedicatedUserTargetRequest,
    x_reauthentication_grant: Union[Unset, str] = UNSET,
) -> Union[ReauthenticationChallenge, ServiceAccountToken]:
    """Let a service account's token serve another target

     Give the service account the template's role on the target (an
    offering's manager, for a site agent) and bind its token there too.
    The secret does not change. The template's required scopes, and those
    of every optional feature the token carries, must be granted there; it
    widens the token, so it needs re-authentication.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ReauthenticationChallenge, ServiceAccountToken]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_reauthentication_grant=x_reauthentication_grant,
        )
    ).parsed
