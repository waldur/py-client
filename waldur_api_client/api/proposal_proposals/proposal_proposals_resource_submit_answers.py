from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.answer_submit_request import AnswerSubmitRequest
from ...models.answer_submit_response import AnswerSubmitResponse
from ...types import Response


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
    *,
    body: list["AnswerSubmitRequest"],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-proposals/{uuid}/resources/{obj_uuid}/submit_answers/",
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[AnswerSubmitResponse, Any]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = AnswerSubmitResponse.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = response.json()
        return response_400
    if response.status_code == 404:
        response_404 = response.json()
        return response_404
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[AnswerSubmitResponse, Any]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: list["AnswerSubmitRequest"],
) -> Response[Union[AnswerSubmitResponse, Any]]:
    """Answer the questions the call offering asks of this resource request. Open to whoever may change the
    proposal's requested resources: the applicant team while the proposal is a draft or a request for
    changes unlocks its resources, and the call team.

    Args:
        uuid (str):
        obj_uuid (str):
        body (list['AnswerSubmitRequest']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerSubmitResponse, Any]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: list["AnswerSubmitRequest"],
) -> Union[AnswerSubmitResponse, Any]:
    """Answer the questions the call offering asks of this resource request. Open to whoever may change the
    proposal's requested resources: the applicant team while the proposal is a draft or a request for
    changes unlocks its resources, and the call team.

    Args:
        uuid (str):
        obj_uuid (str):
        body (list['AnswerSubmitRequest']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AnswerSubmitResponse, Any]
    """

    return sync_detailed(
        uuid=uuid,
        obj_uuid=obj_uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: list["AnswerSubmitRequest"],
) -> Response[Union[AnswerSubmitResponse, Any]]:
    """Answer the questions the call offering asks of this resource request. Open to whoever may change the
    proposal's requested resources: the applicant team while the proposal is a draft or a request for
    changes unlocks its resources, and the call team.

    Args:
        uuid (str):
        obj_uuid (str):
        body (list['AnswerSubmitRequest']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AnswerSubmitResponse, Any]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: list["AnswerSubmitRequest"],
) -> Union[AnswerSubmitResponse, Any]:
    """Answer the questions the call offering asks of this resource request. Open to whoever may change the
    proposal's requested resources: the applicant team while the proposal is a draft or a request for
    changes unlocks its resources, and the call team.

    Args:
        uuid (str):
        obj_uuid (str):
        body (list['AnswerSubmitRequest']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AnswerSubmitResponse, Any]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
            body=body,
        )
    ).parsed
