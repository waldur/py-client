from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.notification_preview_send_request import NotificationPreviewSendRequest
from ...models.notification_preview_send_result import NotificationPreviewSendResult
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: NotificationPreviewSendRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/notification_preview_send/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> NotificationPreviewSendResult:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = NotificationPreviewSendResult.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[NotificationPreviewSendResult]:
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
    body: NotificationPreviewSendRequest,
) -> Response[NotificationPreviewSendResult]:
    """Mail a preview of a mail of the call to oneself

     Render the mail as notification_preview does -- or, given a subject and a text body, a draft of the
    call's wording as notification_preview_draft does -- and mail it to the requesting user's own
    address only, its subject starting with '[Preview] '. The mail is about the synthetic proposal and
    names no real person. For those who may update the call. `sent` is false, with the reason in
    `detail`, when the mail relay refuses it.

    Args:
        uuid (UUID):
        body (NotificationPreviewSendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationPreviewSendResult]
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
    body: NotificationPreviewSendRequest,
) -> NotificationPreviewSendResult:
    """Mail a preview of a mail of the call to oneself

     Render the mail as notification_preview does -- or, given a subject and a text body, a draft of the
    call's wording as notification_preview_draft does -- and mail it to the requesting user's own
    address only, its subject starting with '[Preview] '. The mail is about the synthetic proposal and
    names no real person. For those who may update the call. `sent` is false, with the reason in
    `detail`, when the mail relay refuses it.

    Args:
        uuid (UUID):
        body (NotificationPreviewSendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationPreviewSendResult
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
    body: NotificationPreviewSendRequest,
) -> Response[NotificationPreviewSendResult]:
    """Mail a preview of a mail of the call to oneself

     Render the mail as notification_preview does -- or, given a subject and a text body, a draft of the
    call's wording as notification_preview_draft does -- and mail it to the requesting user's own
    address only, its subject starting with '[Preview] '. The mail is about the synthetic proposal and
    names no real person. For those who may update the call. `sent` is false, with the reason in
    `detail`, when the mail relay refuses it.

    Args:
        uuid (UUID):
        body (NotificationPreviewSendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationPreviewSendResult]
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
    body: NotificationPreviewSendRequest,
) -> NotificationPreviewSendResult:
    """Mail a preview of a mail of the call to oneself

     Render the mail as notification_preview does -- or, given a subject and a text body, a draft of the
    call's wording as notification_preview_draft does -- and mail it to the requesting user's own
    address only, its subject starting with '[Preview] '. The mail is about the synthetic proposal and
    names no real person. For those who may update the call. `sent` is false, with the reason in
    `detail`, when the mail relay refuses it.

    Args:
        uuid (UUID):
        body (NotificationPreviewSendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationPreviewSendResult
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
