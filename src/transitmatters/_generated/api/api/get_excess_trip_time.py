from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error_response import ErrorResponse
from ...models.excess_trip_time_entry import ExcessTripTimeEntry
from ...models.get_excess_trip_time_agg import GetExcessTripTimeAgg
from ...models.get_excess_trip_time_line import GetExcessTripTimeLine
import datetime


def _get_kwargs(
    *,
    line: GetExcessTripTimeLine,
    start_date: datetime.date,
    end_date: datetime.date,
    agg: GetExcessTripTimeAgg,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_line = line.value
    params["line"] = json_line

    json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

    json_agg = agg.value
    params["agg"] = json_agg

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/excess_trip_time",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | list[ExcessTripTimeEntry] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_excess_trip_time_response_item_data in _response_200:
            componentsschemas_excess_trip_time_response_item = (
                ExcessTripTimeEntry.from_dict(
                    componentsschemas_excess_trip_time_response_item_data
                )
            )

            response_200.append(componentsschemas_excess_trip_time_response_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | list[ExcessTripTimeEntry]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    line: GetExcessTripTimeLine,
    start_date: datetime.date,
    end_date: datetime.date,
    agg: GetExcessTripTimeAgg,
) -> Response[ErrorResponse | list[ExcessTripTimeEntry]]:
    """Retrieve the MBTA's excess trip time for the Red, Orange or Blue Line: riders and their wait and
    travel minutes against a baseline.

    Args:
        line (GetExcessTripTimeLine):
        start_date (datetime.date):
        end_date (datetime.date):
        agg (GetExcessTripTimeAgg):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ExcessTripTimeEntry]]
    """

    kwargs = _get_kwargs(
        line=line,
        start_date=start_date,
        end_date=end_date,
        agg=agg,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    line: GetExcessTripTimeLine,
    start_date: datetime.date,
    end_date: datetime.date,
    agg: GetExcessTripTimeAgg,
) -> ErrorResponse | list[ExcessTripTimeEntry] | None:
    """Retrieve the MBTA's excess trip time for the Red, Orange or Blue Line: riders and their wait and
    travel minutes against a baseline.

    Args:
        line (GetExcessTripTimeLine):
        start_date (datetime.date):
        end_date (datetime.date):
        agg (GetExcessTripTimeAgg):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ExcessTripTimeEntry]
    """

    return sync_detailed(
        client=client,
        line=line,
        start_date=start_date,
        end_date=end_date,
        agg=agg,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    line: GetExcessTripTimeLine,
    start_date: datetime.date,
    end_date: datetime.date,
    agg: GetExcessTripTimeAgg,
) -> Response[ErrorResponse | list[ExcessTripTimeEntry]]:
    """Retrieve the MBTA's excess trip time for the Red, Orange or Blue Line: riders and their wait and
    travel minutes against a baseline.

    Args:
        line (GetExcessTripTimeLine):
        start_date (datetime.date):
        end_date (datetime.date):
        agg (GetExcessTripTimeAgg):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ExcessTripTimeEntry]]
    """

    kwargs = _get_kwargs(
        line=line,
        start_date=start_date,
        end_date=end_date,
        agg=agg,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    line: GetExcessTripTimeLine,
    start_date: datetime.date,
    end_date: datetime.date,
    agg: GetExcessTripTimeAgg,
) -> ErrorResponse | list[ExcessTripTimeEntry] | None:
    """Retrieve the MBTA's excess trip time for the Red, Orange or Blue Line: riders and their wait and
    travel minutes against a baseline.

    Args:
        line (GetExcessTripTimeLine):
        start_date (datetime.date):
        end_date (datetime.date):
        agg (GetExcessTripTimeAgg):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ExcessTripTimeEntry]
    """

    return (
        await asyncio_detailed(
            client=client,
            line=line,
            start_date=start_date,
            end_date=end_date,
            agg=agg,
        )
    ).parsed
