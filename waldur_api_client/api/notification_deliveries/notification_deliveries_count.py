from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.my_notification_section_enum import MyNotificationSectionEnum
from ...models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["created_from"] = created_from

    params["created_to"] = created_to

    params["email"] = email

    params["notification_key"] = notification_key

    params["page"] = page

    params["page_size"] = page_size

    json_section: Union[Unset, list[str]] = UNSET
    if not isinstance(section, Unset):
        json_section = []
        for section_item_data in section:
            section_item = section_item_data.value
            json_section.append(section_item)

    params["section"] = json_section

    json_status: Union[Unset, list[str]] = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    params["unseen"] = unseen

    json_user_uuid: Union[Unset, str] = UNSET
    if not isinstance(user_uuid, Unset):
        json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "head",
        "url": "/api/notification-deliveries/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> int:
    if response.status_code == HTTPStatus.OK:
        try:
            return int(response.headers["x-result-count"])
        except KeyError:
            raise errors.UnexpectedStatus(
                response.status_code,
                b"Expected 'X-Result-Count' header for HEAD request, but it was not found.",
                response.url,
            )
        except ValueError:
            count_val = response.headers.get("x-result-count")
            msg = f"Expected 'X-Result-Count' header to be an integer, but got '{count_val}'."
            raise errors.UnexpectedStatus(response.status_code, msg.encode(), response.url)
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[int]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        created_from=created_from,
        created_to=created_to,
        email=email,
        notification_key=notification_key,
        page=page,
        page_size=page_size,
        section=section,
        status=status,
        unseen=unseen,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return sync_detailed(
        client=client,
        created_from=created_from,
        created_to=created_to,
        email=email,
        notification_key=notification_key,
        page=page,
        page_size=page_size,
        section=section,
        status=status,
        unseen=unseen,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        created_from=created_from,
        created_to=created_to,
        email=email,
        notification_key=notification_key,
        page=page,
        page_size=page_size,
        section=section,
        status=status,
        unseen=unseen,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return (
        await asyncio_detailed(
            client=client,
            created_from=created_from,
            created_to=created_to,
            email=email,
            notification_key=notification_key,
            page=page,
            page_size=page_size,
            section=section,
            status=status,
            unseen=unseen,
            user_uuid=user_uuid,
        )
    ).parsed
