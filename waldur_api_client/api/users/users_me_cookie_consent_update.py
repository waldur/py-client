from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cookie_consent import CookieConsent
from ...models.cookie_consent_decision_request import CookieConsentDecisionRequest
from ...types import Response


def _get_kwargs(
    *,
    body: CookieConsentDecisionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/users/me/cookie-consent/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> CookieConsent:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CookieConsent.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[CookieConsent]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CookieConsentDecisionRequest,
) -> Response[CookieConsent]:
    """Record the current user's cookie consent

     Give, refuse or withdraw consent to the optional cookies. Only the user can, through their own sign-
    in. The decision is read back as cookie_consent on users/me/.

    Args:
        body (CookieConsentDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CookieConsent]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CookieConsentDecisionRequest,
) -> CookieConsent:
    """Record the current user's cookie consent

     Give, refuse or withdraw consent to the optional cookies. Only the user can, through their own sign-
    in. The decision is read back as cookie_consent on users/me/.

    Args:
        body (CookieConsentDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CookieConsent
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CookieConsentDecisionRequest,
) -> Response[CookieConsent]:
    """Record the current user's cookie consent

     Give, refuse or withdraw consent to the optional cookies. Only the user can, through their own sign-
    in. The decision is read back as cookie_consent on users/me/.

    Args:
        body (CookieConsentDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CookieConsent]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CookieConsentDecisionRequest,
) -> CookieConsent:
    """Record the current user's cookie consent

     Give, refuse or withdraw consent to the optional cookies. Only the user can, through their own sign-
    in. The decision is read back as cookie_consent on users/me/.

    Args:
        body (CookieConsentDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CookieConsent
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
