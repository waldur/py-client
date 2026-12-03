from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dedicated_user_target_request import DedicatedUserTargetRequest
from ...models.service_account_token import ServiceAccountToken
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: DedicatedUserTargetRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/service-account-tokens/{uuid}/remove_target/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> ServiceAccountToken:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ServiceAccountToken.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ServiceAccountToken]:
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
) -> Response[ServiceAccountToken]:
    """Stop a service account's token serving a target

     Unbind the token from the target, and take the template's role
    there from the service account unless another of its active tokens is
    still bound there. The last binding cannot be removed: a token with
    none is unrestricted.

    Args:
        uuid (UUID):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAccountToken]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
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
) -> ServiceAccountToken:
    """Stop a service account's token serving a target

     Unbind the token from the target, and take the template's role
    there from the service account unless another of its active tokens is
    still bound there. The last binding cannot be removed: a token with
    none is unrestricted.

    Args:
        uuid (UUID):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAccountToken
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: DedicatedUserTargetRequest,
) -> Response[ServiceAccountToken]:
    """Stop a service account's token serving a target

     Unbind the token from the target, and take the template's role
    there from the service account unless another of its active tokens is
    still bound there. The last binding cannot be removed: a token with
    none is unrestricted.

    Args:
        uuid (UUID):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAccountToken]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: DedicatedUserTargetRequest,
) -> ServiceAccountToken:
    """Stop a service account's token serving a target

     Unbind the token from the target, and take the template's role
    there from the service account unless another of its active tokens is
    still bound there. The last binding cannot be removed: a token with
    none is unrestricted.

    Args:
        uuid (UUID):
        body (DedicatedUserTargetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAccountToken
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
