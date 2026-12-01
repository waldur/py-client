from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_resource_role import UserResourceRole
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


def _get_kwargs(
    uuid: UUID,
    *,
    civil_number: str,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["civil_number"] = civil_number

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/marketplace-provider-offerings/{uuid}/user_resource_roles/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["UserResourceRole"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = UserResourceRole.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["UserResourceRole"]]:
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
    civil_number: str,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[list["UserResourceRole"]]:
    """List a user's roles on the offering's resources

     Active roles the user with the given civil number holds on the offering's non-terminated resources
    and their resource projects. Meant for an identity provider that turns them into group claims at
    login. Answers only when the offering exposes civil_number to the provider. Roles that are revoked,
    expired or switched off, and roles of deactivated users, are left out. When the offering enforces
    terms of service, roles of users who have not accepted them are left out too, except for staff and
    support callers, who bypass that filter. Call it as a dedicated user that is neither staff nor
    support and is an offering manager of the listed offerings. The civil number travels in the query
    string: mask the civil_number parameter in reverse proxy access logs.

    Args:
        uuid (UUID):
        civil_number (str):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['UserResourceRole']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        civil_number=civil_number,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    civil_number: str,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> list["UserResourceRole"]:
    """List a user's roles on the offering's resources

     Active roles the user with the given civil number holds on the offering's non-terminated resources
    and their resource projects. Meant for an identity provider that turns them into group claims at
    login. Answers only when the offering exposes civil_number to the provider. Roles that are revoked,
    expired or switched off, and roles of deactivated users, are left out. When the offering enforces
    terms of service, roles of users who have not accepted them are left out too, except for staff and
    support callers, who bypass that filter. Call it as a dedicated user that is neither staff nor
    support and is an offering manager of the listed offerings. The civil number travels in the query
    string: mask the civil_number parameter in reverse proxy access logs.

    Args:
        uuid (UUID):
        civil_number (str):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['UserResourceRole']
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        civil_number=civil_number,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    civil_number: str,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[list["UserResourceRole"]]:
    """List a user's roles on the offering's resources

     Active roles the user with the given civil number holds on the offering's non-terminated resources
    and their resource projects. Meant for an identity provider that turns them into group claims at
    login. Answers only when the offering exposes civil_number to the provider. Roles that are revoked,
    expired or switched off, and roles of deactivated users, are left out. When the offering enforces
    terms of service, roles of users who have not accepted them are left out too, except for staff and
    support callers, who bypass that filter. Call it as a dedicated user that is neither staff nor
    support and is an offering manager of the listed offerings. The civil number travels in the query
    string: mask the civil_number parameter in reverse proxy access logs.

    Args:
        uuid (UUID):
        civil_number (str):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['UserResourceRole']]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        civil_number=civil_number,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    civil_number: str,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> list["UserResourceRole"]:
    """List a user's roles on the offering's resources

     Active roles the user with the given civil number holds on the offering's non-terminated resources
    and their resource projects. Meant for an identity provider that turns them into group claims at
    login. Answers only when the offering exposes civil_number to the provider. Roles that are revoked,
    expired or switched off, and roles of deactivated users, are left out. When the offering enforces
    terms of service, roles of users who have not accepted them are left out too, except for staff and
    support callers, who bypass that filter. Call it as a dedicated user that is neither staff nor
    support and is an offering manager of the listed offerings. The civil number travels in the query
    string: mask the civil_number parameter in reverse proxy access logs.

    Args:
        uuid (UUID):
        civil_number (str):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['UserResourceRole']
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            civil_number=civil_number,
            page=page,
            page_size=page_size,
        )
    ).parsed


def sync_all(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    civil_number: str,
) -> list["UserResourceRole"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        civil_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['UserResourceRole']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[UserResourceRole] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        civil_number=civil_number,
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
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    civil_number: str,
) -> list["UserResourceRole"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        uuid (UUID):
        civil_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['UserResourceRole']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[UserResourceRole] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        uuid=uuid,
        civil_number=civil_number,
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
