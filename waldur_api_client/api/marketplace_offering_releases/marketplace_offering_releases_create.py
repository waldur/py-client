from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.offering_release import OfferingRelease
from ...models.offering_release_request import OfferingReleaseRequest
from ...types import Response


def _get_kwargs(
    *,
    body: OfferingReleaseRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/marketplace-offering-releases/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> OfferingRelease:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = OfferingRelease.from_dict(response.json())

        return response_201
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[OfferingRelease]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: OfferingReleaseRequest,
) -> Response[OfferingRelease]:
    """Create an offering release

     Adds a release to an offering. The version must be SemVer 2.0.0 and differ in precedence from the
    offering's other releases.

    Args:
        body (OfferingReleaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferingRelease]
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
    body: OfferingReleaseRequest,
) -> OfferingRelease:
    """Create an offering release

     Adds a release to an offering. The version must be SemVer 2.0.0 and differ in precedence from the
    offering's other releases.

    Args:
        body (OfferingReleaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferingRelease
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: OfferingReleaseRequest,
) -> Response[OfferingRelease]:
    """Create an offering release

     Adds a release to an offering. The version must be SemVer 2.0.0 and differ in precedence from the
    offering's other releases.

    Args:
        body (OfferingReleaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferingRelease]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: OfferingReleaseRequest,
) -> OfferingRelease:
    """Create an offering release

     Adds a release to an offering. The version must be SemVer 2.0.0 and differ in precedence from the
    offering's other releases.

    Args:
        body (OfferingReleaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferingRelease
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
