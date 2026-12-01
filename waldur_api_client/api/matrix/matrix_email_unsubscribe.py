from http import HTTPStatus
from typing import Any, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.matrix_email_unsubscribe_request import MatrixEmailUnsubscribeRequest
from ...models.matrix_email_unsubscribe_result import MatrixEmailUnsubscribeResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MatrixEmailUnsubscribeRequest,
    token: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["token"] = token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/matrix/email-unsubscribe/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[Any, MatrixEmailUnsubscribeResult]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = MatrixEmailUnsubscribeResult.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, MatrixEmailUnsubscribeResult]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: MatrixEmailUnsubscribeRequest,
    token: Union[Unset, str] = UNSET,
) -> Response[Union[Any, MatrixEmailUnsubscribeResult]]:
    """Unsubscribe from chat mail

     Sets the chat email level of the user the token names to off. Repeating it changes nothing. Only a
    POST does it: link scanners follow links.

    Args:
        token (Union[Unset, str]):
        body (MatrixEmailUnsubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MatrixEmailUnsubscribeResult]]
    """

    kwargs = _get_kwargs(
        body=body,
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: MatrixEmailUnsubscribeRequest,
    token: Union[Unset, str] = UNSET,
) -> Union[Any, MatrixEmailUnsubscribeResult]:
    """Unsubscribe from chat mail

     Sets the chat email level of the user the token names to off. Repeating it changes nothing. Only a
    POST does it: link scanners follow links.

    Args:
        token (Union[Unset, str]):
        body (MatrixEmailUnsubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MatrixEmailUnsubscribeResult]
    """

    return sync_detailed(
        client=client,
        body=body,
        token=token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: MatrixEmailUnsubscribeRequest,
    token: Union[Unset, str] = UNSET,
) -> Response[Union[Any, MatrixEmailUnsubscribeResult]]:
    """Unsubscribe from chat mail

     Sets the chat email level of the user the token names to off. Repeating it changes nothing. Only a
    POST does it: link scanners follow links.

    Args:
        token (Union[Unset, str]):
        body (MatrixEmailUnsubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MatrixEmailUnsubscribeResult]]
    """

    kwargs = _get_kwargs(
        body=body,
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: MatrixEmailUnsubscribeRequest,
    token: Union[Unset, str] = UNSET,
) -> Union[Any, MatrixEmailUnsubscribeResult]:
    """Unsubscribe from chat mail

     Sets the chat email level of the user the token names to off. Repeating it changes nothing. Only a
    POST does it: link scanners follow links.

    Args:
        token (Union[Unset, str]):
        body (MatrixEmailUnsubscribeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MatrixEmailUnsubscribeResult]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            token=token,
        )
    ).parsed
