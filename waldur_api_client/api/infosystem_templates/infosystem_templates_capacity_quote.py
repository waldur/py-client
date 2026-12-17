from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.capacity_quote import CapacityQuote
from ...models.capacity_quote_request_request import CapacityQuoteRequestRequest
from ...types import Response


def _get_kwargs(
    *,
    body: CapacityQuoteRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/infosystem-templates/capacity_quote/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> CapacityQuote:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CapacityQuote.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[CapacityQuote]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CapacityQuoteRequestRequest,
) -> Response[CapacityQuote]:
    """Price raw capacity for an organization: each sizing (an
    environment in a year of a forecast) on the offerings of a category,
    with the cheapest plan that covers it. By the plans' own estimates,
    or with ``exact`` by simulating the organization's month. Nothing is
    saved.

    Args:
        body (CapacityQuoteRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CapacityQuote]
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
    body: CapacityQuoteRequestRequest,
) -> CapacityQuote:
    """Price raw capacity for an organization: each sizing (an
    environment in a year of a forecast) on the offerings of a category,
    with the cheapest plan that covers it. By the plans' own estimates,
    or with ``exact`` by simulating the organization's month. Nothing is
    saved.

    Args:
        body (CapacityQuoteRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CapacityQuote
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CapacityQuoteRequestRequest,
) -> Response[CapacityQuote]:
    """Price raw capacity for an organization: each sizing (an
    environment in a year of a forecast) on the offerings of a category,
    with the cheapest plan that covers it. By the plans' own estimates,
    or with ``exact`` by simulating the organization's month. Nothing is
    saved.

    Args:
        body (CapacityQuoteRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CapacityQuote]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CapacityQuoteRequestRequest,
) -> CapacityQuote:
    """Price raw capacity for an organization: each sizing (an
    environment in a year of a forecast) on the offerings of a category,
    with the cheapest plan that covers it. By the plans' own estimates,
    or with ``exact`` by simulating the organization's month. Nothing is
    saved.

    Args:
        body (CapacityQuoteRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CapacityQuote
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
