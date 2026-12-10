from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reauthentication_challenge import ReauthenticationChallenge
from ...models.resource_api_key import ResourceApiKey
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
        "method": "get",
        "url": f"/api/marketplace-resource-api-keys/{uuid}/reveal/",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[ReauthenticationChallenge, ResourceApiKey]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ResourceApiKey.from_dict(response.json())

        return response_200
    if response.status_code == 401:
        response_401 = ReauthenticationChallenge.from_dict(response.json())

        return response_401
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[ReauthenticationChallenge, ResourceApiKey]]:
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
) -> Response[Union[ReauthenticationChallenge, ResourceApiKey]]:
    """Reveal an API key (deprecated: use POST)

     Returns the decrypted key value. A key with an assignee is revealed only to the assignee. Any other
    key is revealed to whoever holds RESOURCE.REVEAL_API_KEY on the resource's project or organization.
    Staff and support are no exception, and a reveal while impersonating a user is refused with 403.
    Signed in with the API token or a session, the request needs a re-authentication grant for
    reveal_api_key in X-Reauthentication-Grant, or gets a 401 challenge; a user who signs in only
    through an identity provider, with no method to re-authenticate with, reveals without one. A
    personal access token needs no grant: it reveals a key only when it carries RESOURCE.REVEAL_API_KEY
    and is unbound or bound to the key's resource, project or organization; otherwise it is refused with
    403. An OIDC access token needs no grant either. Audit-logged. Deprecated: reveal with POST; GET
    will be removed.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ReauthenticationChallenge, ResourceApiKey]]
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
) -> Union[ReauthenticationChallenge, ResourceApiKey]:
    """Reveal an API key (deprecated: use POST)

     Returns the decrypted key value. A key with an assignee is revealed only to the assignee. Any other
    key is revealed to whoever holds RESOURCE.REVEAL_API_KEY on the resource's project or organization.
    Staff and support are no exception, and a reveal while impersonating a user is refused with 403.
    Signed in with the API token or a session, the request needs a re-authentication grant for
    reveal_api_key in X-Reauthentication-Grant, or gets a 401 challenge; a user who signs in only
    through an identity provider, with no method to re-authenticate with, reveals without one. A
    personal access token needs no grant: it reveals a key only when it carries RESOURCE.REVEAL_API_KEY
    and is unbound or bound to the key's resource, project or organization; otherwise it is refused with
    403. An OIDC access token needs no grant either. Audit-logged. Deprecated: reveal with POST; GET
    will be removed.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ReauthenticationChallenge, ResourceApiKey]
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
) -> Response[Union[ReauthenticationChallenge, ResourceApiKey]]:
    """Reveal an API key (deprecated: use POST)

     Returns the decrypted key value. A key with an assignee is revealed only to the assignee. Any other
    key is revealed to whoever holds RESOURCE.REVEAL_API_KEY on the resource's project or organization.
    Staff and support are no exception, and a reveal while impersonating a user is refused with 403.
    Signed in with the API token or a session, the request needs a re-authentication grant for
    reveal_api_key in X-Reauthentication-Grant, or gets a 401 challenge; a user who signs in only
    through an identity provider, with no method to re-authenticate with, reveals without one. A
    personal access token needs no grant: it reveals a key only when it carries RESOURCE.REVEAL_API_KEY
    and is unbound or bound to the key's resource, project or organization; otherwise it is refused with
    403. An OIDC access token needs no grant either. Audit-logged. Deprecated: reveal with POST; GET
    will be removed.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ReauthenticationChallenge, ResourceApiKey]]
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
) -> Union[ReauthenticationChallenge, ResourceApiKey]:
    """Reveal an API key (deprecated: use POST)

     Returns the decrypted key value. A key with an assignee is revealed only to the assignee. Any other
    key is revealed to whoever holds RESOURCE.REVEAL_API_KEY on the resource's project or organization.
    Staff and support are no exception, and a reveal while impersonating a user is refused with 403.
    Signed in with the API token or a session, the request needs a re-authentication grant for
    reveal_api_key in X-Reauthentication-Grant, or gets a 401 challenge; a user who signs in only
    through an identity provider, with no method to re-authenticate with, reveals without one. A
    personal access token needs no grant: it reveals a key only when it carries RESOURCE.REVEAL_API_KEY
    and is unbound or bound to the key's resource, project or organization; otherwise it is refused with
    403. An OIDC access token needs no grant either. Audit-logged. Deprecated: reveal with POST; GET
    will be removed.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ReauthenticationChallenge, ResourceApiKey]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_reauthentication_grant=x_reauthentication_grant,
        )
    ).parsed
