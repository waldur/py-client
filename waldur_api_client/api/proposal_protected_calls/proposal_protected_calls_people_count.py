from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call_person_kind_enum import CallPersonKindEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_evaluator_role_uuid: Union[Unset, str] = UNSET
    if not isinstance(evaluator_role_uuid, Unset):
        json_evaluator_role_uuid = str(evaluator_role_uuid)
    params["evaluator_role_uuid"] = json_evaluator_role_uuid

    json_kind: Union[Unset, list[str]] = UNSET
    if not isinstance(kind, Unset):
        json_kind = []
        for kind_item_data in kind:
            kind_item = kind_item_data.value
            json_kind.append(kind_item)

    params["kind"] = json_kind

    params["page"] = page

    params["page_size"] = page_size

    json_panel_uuid: Union[Unset, str] = UNSET
    if not isinstance(panel_uuid, Unset):
        json_panel_uuid = str(panel_uuid)
    params["panel_uuid"] = json_panel_uuid

    params["search_string"] = search_string

    json_user_uuid: Union[Unset, str] = UNSET
    if not isinstance(user_uuid, Unset):
        json_user_uuid = str(user_uuid)
    params["user_uuid"] = json_user_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "head",
        "url": f"/api/proposal-protected-calls/{uuid}/people/",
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
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[int]:
    """List the call's people and their positions

     Get number of items in the collection matching the request parameters.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> int:
    """List the call's people and their positions

     Get number of items in the collection matching the request parameters.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> Response[int]:
    """List the call's people and their positions

     Get number of items in the collection matching the request parameters.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        evaluator_role_uuid=evaluator_role_uuid,
        kind=kind,
        page=page,
        page_size=page_size,
        panel_uuid=panel_uuid,
        search_string=search_string,
        user_uuid=user_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    evaluator_role_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[CallPersonKindEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    panel_uuid: Union[Unset, UUID] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    user_uuid: Union[Unset, UUID] = UNSET,
) -> int:
    """List the call's people and their positions

     Get number of items in the collection matching the request parameters.

    Args:
        uuid (UUID):
        evaluator_role_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[CallPersonKindEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        panel_uuid (Union[Unset, UUID]):
        search_string (Union[Unset, str]):
        user_uuid (Union[Unset, UUID]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            evaluator_role_uuid=evaluator_role_uuid,
            kind=kind,
            page=page,
            page_size=page_size,
            panel_uuid=panel_uuid,
            search_string=search_string,
            user_uuid=user_uuid,
        )
    ).parsed
