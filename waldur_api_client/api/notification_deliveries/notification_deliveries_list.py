from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.my_notification_section_enum import MyNotificationSectionEnum
from ...models.notification_delivery import NotificationDelivery
from ...models.notification_delivery_status_enum import NotificationDeliveryStatusEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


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
        "method": "get",
        "url": "/api/notification-deliveries/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["NotificationDelivery"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = NotificationDelivery.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["NotificationDelivery"]]:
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
) -> Response[list["NotificationDelivery"]]:
    """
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
        Response[list['NotificationDelivery']]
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
) -> list["NotificationDelivery"]:
    """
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
        list['NotificationDelivery']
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
) -> Response[list["NotificationDelivery"]]:
    """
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
        Response[list['NotificationDelivery']]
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
) -> list["NotificationDelivery"]:
    """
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
        list['NotificationDelivery']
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


def sync_all(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["NotificationDelivery"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['NotificationDelivery']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[NotificationDelivery] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        created_from=created_from,
        created_to=created_to,
        email=email,
        notification_key=notification_key,
        section=section,
        status=status,
        unseen=unseen,
        user_uuid=user_uuid,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = client.get_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = client.get_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results


async def asyncio_all(
    *,
    client: AuthenticatedClient,
    created_from: Union[Unset, float] = UNSET,
    created_to: Union[Unset, float] = UNSET,
    email: Union[Unset, str] = UNSET,
    notification_key: Union[Unset, str] = UNSET,
    section: Union[Unset, list[MyNotificationSectionEnum]] = UNSET,
    status: Union[Unset, list[NotificationDeliveryStatusEnum]] = UNSET,
    unseen: Union[Unset, bool] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> list["NotificationDelivery"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        created_from (Union[Unset, float]):
        created_to (Union[Unset, float]):
        email (Union[Unset, str]):
        notification_key (Union[Unset, str]):
        section (Union[Unset, list[MyNotificationSectionEnum]]):
        status (Union[Unset, list[NotificationDeliveryStatusEnum]]):
        unseen (Union[Unset, bool]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['NotificationDelivery']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[NotificationDelivery] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        created_from=created_from,
        created_to=created_to,
        email=email,
        notification_key=notification_key,
        section=section,
        status=status,
        unseen=unseen,
        user_uuid=user_uuid,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = await client.get_async_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = await client.get_async_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results
