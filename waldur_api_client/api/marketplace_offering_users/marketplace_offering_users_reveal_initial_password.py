from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.offering_user_initial_password import OfferingUserInitialPassword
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
        "url": f"/api/marketplace-offering-users/{uuid}/reveal_initial_password/",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[OfferingUserInitialPassword, ReauthenticationChallenge]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = OfferingUserInitialPassword.from_dict(response.json())

        return response_200
    if response.status_code == 401:
        response_401 = ReauthenticationChallenge.from_dict(response.json())

        return response_401
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[OfferingUserInitialPassword, ReauthenticationChallenge]]:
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
) -> Response[Union[OfferingUserInitialPassword, ReauthenticationChallenge]]:
    """Reveal the user's initial password

     Returns the password the site agent created the user's account with at the backend. Revealed only to
    the user it belongs to, signed in as themselves: refused with 403 to anyone else, to staff
    impersonating the user, and to a personal access token. Signed in with the API token or a session,
    the request needs a re-authentication grant for reveal_initial_password in X-Reauthentication-Grant,
    or gets a 401 challenge; a user who signs in only through an identity provider, with no method to
    re-authenticate with, reveals without one, as does an OIDC access token. Audit-logged. It is the
    initial password: once the user changes it at the backend, it no longer works.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[OfferingUserInitialPassword, ReauthenticationChallenge]]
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
) -> Union[OfferingUserInitialPassword, ReauthenticationChallenge]:
    """Reveal the user's initial password

     Returns the password the site agent created the user's account with at the backend. Revealed only to
    the user it belongs to, signed in as themselves: refused with 403 to anyone else, to staff
    impersonating the user, and to a personal access token. Signed in with the API token or a session,
    the request needs a re-authentication grant for reveal_initial_password in X-Reauthentication-Grant,
    or gets a 401 challenge; a user who signs in only through an identity provider, with no method to
    re-authenticate with, reveals without one, as does an OIDC access token. Audit-logged. It is the
    initial password: once the user changes it at the backend, it no longer works.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[OfferingUserInitialPassword, ReauthenticationChallenge]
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
) -> Response[Union[OfferingUserInitialPassword, ReauthenticationChallenge]]:
    """Reveal the user's initial password

     Returns the password the site agent created the user's account with at the backend. Revealed only to
    the user it belongs to, signed in as themselves: refused with 403 to anyone else, to staff
    impersonating the user, and to a personal access token. Signed in with the API token or a session,
    the request needs a re-authentication grant for reveal_initial_password in X-Reauthentication-Grant,
    or gets a 401 challenge; a user who signs in only through an identity provider, with no method to
    re-authenticate with, reveals without one, as does an OIDC access token. Audit-logged. It is the
    initial password: once the user changes it at the backend, it no longer works.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[OfferingUserInitialPassword, ReauthenticationChallenge]]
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
) -> Union[OfferingUserInitialPassword, ReauthenticationChallenge]:
    """Reveal the user's initial password

     Returns the password the site agent created the user's account with at the backend. Revealed only to
    the user it belongs to, signed in as themselves: refused with 403 to anyone else, to staff
    impersonating the user, and to a personal access token. Signed in with the API token or a session,
    the request needs a re-authentication grant for reveal_initial_password in X-Reauthentication-Grant,
    or gets a 401 challenge; a user who signs in only through an identity provider, with no method to
    re-authenticate with, reveals without one, as does an OIDC access token. Audit-logged. It is the
    initial password: once the user changes it at the backend, it no longer works.

    Args:
        uuid (UUID):
        x_reauthentication_grant (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[OfferingUserInitialPassword, ReauthenticationChallenge]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_reauthentication_grant=x_reauthentication_grant,
        )
    ).parsed
