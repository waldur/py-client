from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call_notification_override import CallNotificationOverride
from ...models.call_notification_override_request import CallNotificationOverrideRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: CallNotificationOverrideRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/notification_overrides/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> CallNotificationOverride:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CallNotificationOverride.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[CallNotificationOverride]:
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
    body: CallNotificationOverrideRequest,
) -> Response[CallNotificationOverride]:
    """Word a mail of the call itself: subject, text body and HTML body, replacing the portal's wording for
    that mail on this call. With `step`, the step mail is worded for that step only, in place of the
    call's wording. Replaces the earlier wording of the same mail (and step). Validated by rendering it
    in the sandbox against an example context; errors are given by field.

    Args:
        uuid (UUID):
        body (CallNotificationOverrideRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallNotificationOverride]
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
    body: CallNotificationOverrideRequest,
) -> CallNotificationOverride:
    """Word a mail of the call itself: subject, text body and HTML body, replacing the portal's wording for
    that mail on this call. With `step`, the step mail is worded for that step only, in place of the
    call's wording. Replaces the earlier wording of the same mail (and step). Validated by rendering it
    in the sandbox against an example context; errors are given by field.

    Args:
        uuid (UUID):
        body (CallNotificationOverrideRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallNotificationOverride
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
    body: CallNotificationOverrideRequest,
) -> Response[CallNotificationOverride]:
    """Word a mail of the call itself: subject, text body and HTML body, replacing the portal's wording for
    that mail on this call. With `step`, the step mail is worded for that step only, in place of the
    call's wording. Replaces the earlier wording of the same mail (and step). Validated by rendering it
    in the sandbox against an example context; errors are given by field.

    Args:
        uuid (UUID):
        body (CallNotificationOverrideRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallNotificationOverride]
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
    body: CallNotificationOverrideRequest,
) -> CallNotificationOverride:
    """Word a mail of the call itself: subject, text body and HTML body, replacing the portal's wording for
    that mail on this call. With `step`, the step mail is worded for that step only, in place of the
    call's wording. Replaces the earlier wording of the same mail (and step). Validated by rendering it
    in the sandbox against an example context; errors are given by field.

    Args:
        uuid (UUID):
        body (CallNotificationOverrideRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallNotificationOverride
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
