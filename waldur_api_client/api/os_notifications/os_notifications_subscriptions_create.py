from http import HTTPStatus
from typing import Any, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.web_push_subscribe_request import WebPushSubscribeRequest
from ...models.web_push_subscription import WebPushSubscription
from ...types import Response


def _get_kwargs(
    *,
    body: WebPushSubscribeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/os-notifications/subscriptions/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[Any, WebPushSubscription]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = WebPushSubscription.from_dict(response.json())

        return response_200
    if response.status_code == 201:
        response_201 = WebPushSubscription.from_dict(response.json())

        return response_201
    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, WebPushSubscription]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: WebPushSubscribeRequest,
) -> Response[Union[Any, WebPushSubscription]]:
    """Subscribe this browser to OS notifications

     Creates the subscription, or refreshes it when the endpoint is already known. Browsers post it again
    on every app load.

    Args:
        body (WebPushSubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, WebPushSubscription]]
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
    body: WebPushSubscribeRequest,
) -> Union[Any, WebPushSubscription]:
    """Subscribe this browser to OS notifications

     Creates the subscription, or refreshes it when the endpoint is already known. Browsers post it again
    on every app load.

    Args:
        body (WebPushSubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, WebPushSubscription]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: WebPushSubscribeRequest,
) -> Response[Union[Any, WebPushSubscription]]:
    """Subscribe this browser to OS notifications

     Creates the subscription, or refreshes it when the endpoint is already known. Browsers post it again
    on every app load.

    Args:
        body (WebPushSubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, WebPushSubscription]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: WebPushSubscribeRequest,
) -> Union[Any, WebPushSubscription]:
    """Subscribe this browser to OS notifications

     Creates the subscription, or refreshes it when the endpoint is already known. Browsers post it again
    on every app load.

    Args:
        body (WebPushSubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, WebPushSubscription]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
