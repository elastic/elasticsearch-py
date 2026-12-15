#  Licensed to Elasticsearch B.V. under one or more contributor
#  license agreements. See the NOTICE file distributed with
#  this work for additional information regarding copyright
#  ownership. Elasticsearch B.V. licenses this file to you under
#  the Apache License, Version 2.0 (the "License"); you may
#  not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
# 	http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing,
#  software distributed under the License is distributed on an
#  "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
#  KIND, either express or implied.  See the License for the
#  specific language governing permissions and limitations
#  under the License.

import typing as t

from elastic_transport import ObjectApiResponse, TextApiResponse

from ._base import NamespacedClient
from .utils import (
    SKIP_IN_PATH,
    Stability,
    _availability_warning,
    _quote,
    _rewrite_parameters,
)


class PrometheusClient(NamespacedClient):

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def label_values(
        self,
        *,
        name: str,
        index: t.Optional[str] = None,
        end: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        match: t.Optional[t.Sequence[str]] = None,
        pretty: t.Optional[bool] = None,
        start: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Get Prometheus label values.</p>
          <p>Get the sorted deduplicated values of one label on the matching time series.
          Label names can use the OpenMetrics <code>U__</code> encoding for characters that are not valid in Prometheus label names.
          An unknown label returns an empty list.
          The endpoint mirrors the Prometheus <code>/api/v1/label/{name}/values</code> endpoint.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-label-values>`_

        :param name: The name of the label. On Serverless and on Elasticsearch 9.7.0
            and later, a one-day read limit applies when this path part is `__name__`.
            Values of any other label use the requested range.
        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param end: The end of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to the current time. On Serverless and on Elasticsearch
            9.7.0 and later, when `name` is `__name__`, this value is the upper bound
            of the range. The one-day limit is counted back from this value: the endpoint
            reads the most recent day that ends at `end`, or from `start` if `start`
            is later than one day before `end`. The limit does not move `end`. If this
            value is in the future, the limit is counted back from the current time instead.
            Values of any other label use the requested range. On Elasticsearch 9.7.0
            and later, `esql.query.metrics_info_max_time_range` changes how far back
            from this value is read. To remove the limit, use a setting value of `-1`.
            `esql.query.metrics_info_max_time_range` is not available on Serverless.
        :param limit: The maximum number of label values to return. `0` means no limit
            from the request. The cluster can still truncate the response with the `esql.query.result_truncation_max_size`
            setting.
        :param match: Repeated series selectors, for example `up{job="prometheus"}`.
            If you omit all of them, every series in the time range is considered.
        :param start: The start of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to 24 hours before `end`. On Serverless and on Elasticsearch
            9.7.0 and later, when `name` is `__name__`, this value is the lower bound
            of the range. If it is at most one day before `end`, the endpoint reads from
            this value. If it is earlier than that, the endpoint instead reads from one
            day before `end`, and the response includes a warning. The default of 24
            hours before `end` is within that limit, so it is read in full. Values of
            any other label use the requested range. On Elasticsearch 9.7.0 and later,
            `esql.query.metrics_info_max_time_range` changes how far before `end` this
            value is honored. To remove the limit, use a setting value of `-1`. `esql.query.metrics_info_max_time_range`
            is not available on Serverless.
        """
        if name in SKIP_IN_PATH:
            raise ValueError("Empty value passed for parameter 'name'")
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH and name not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index), "name": _quote(name)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/label/{__path_parts["name"]}/values'
        elif name not in SKIP_IN_PATH:
            __path_parts = {"name": _quote(name)}
            __path = f'/_prometheus/api/v1/label/{__path_parts["name"]}/values'
        else:
            raise ValueError("Couldn't find a path for the given parameters")
        __query: t.Dict[str, t.Any] = {}
        if end is not None:
            __query["end"] = end
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if match is not None:
            __query["match[]"] = match
        if pretty is not None:
            __query["pretty"] = pretty
        if start is not None:
            __query["start"] = start
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "GET",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.label_values",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def labels(
        self,
        *,
        index: t.Optional[str] = None,
        end: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        match: t.Optional[t.Sequence[str]] = None,
        pretty: t.Optional[bool] = None,
        start: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Get Prometheus label names.</p>
          <p>Get the sorted names of the labels present on the matching time series.
          The endpoint mirrors the Prometheus <code>/api/v1/labels</code> endpoint.</p>
          <p>GET requests send parameters in the query string.
          On Serverless and on Elasticsearch 9.5.0 and later, POST requests send the same parameters as an <code>application/x-www-form-urlencoded</code> body.
          Form-encoded POST requests are accepted only on authenticated TLS connections.
          If you send the same parameter in both the query string and the form body, the API returns <code>400</code> with the standard Elasticsearch error body.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-labels>`_

        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param end: The end of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to the current time. On Serverless and on Elasticsearch
            9.7.0 and later, this value is the upper bound of the range. The one-day
            limit is counted back from this value: the endpoint reads the most recent
            day that ends at `end`, or from `start` if `start` is later than one day
            before `end`. The limit does not move `end`. If this value is in the future,
            the limit is counted back from the current time instead. On Elasticsearch
            9.7.0 and later, `esql.query.metrics_info_max_time_range` changes how far
            back from this value is read. To remove the limit, use a setting value of
            `-1`. `esql.query.metrics_info_max_time_range` is not available on Serverless.
        :param limit: The maximum number of label names to return. `0` means no limit
            from the request. The cluster can still truncate the response with the `esql.query.result_truncation_max_size`
            setting.
        :param match: Repeated series selectors, for example `up{job="prometheus"}`.
            If you omit all of them, every series in the time range is considered.
        :param start: The start of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to 24 hours before `end`. On Serverless and on Elasticsearch
            9.7.0 and later, this value is the lower bound of the range. If it is at
            most one day before `end`, the endpoint reads from this value. If it is earlier
            than that, the endpoint instead reads from one day before `end`, and the
            response includes a warning. The default of 24 hours before `end` is within
            that limit, so it is read in full. On Elasticsearch 9.7.0 and later, `esql.query.metrics_info_max_time_range`
            changes how far before `end` this value is honored. To remove the limit,
            use a setting value of `-1`. `esql.query.metrics_info_max_time_range` is
            not available on Serverless.
        """
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/labels'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/labels"
        __query: t.Dict[str, t.Any] = {}
        if end is not None:
            __query["end"] = end
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if match is not None:
            __query["match[]"] = match
        if pretty is not None:
            __query["pretty"] = pretty
        if start is not None:
            __query["start"] = start
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.labels",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def metadata(
        self,
        *,
        index: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        limit_per_metric: t.Optional[int] = None,
        metric: t.Optional[str] = None,
        pretty: t.Optional[bool] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Get Prometheus metric metadata.</p>
          <p>Get the type and unit of the metrics in time series data streams, over a 24-hour lookback unless <code>esql.query.metrics_info_max_time_range</code> is set below 24 hours on Elasticsearch 9.7.0 and later.
          The <code>help</code> field is always an empty string.
          The endpoint mirrors the Prometheus <code>/api/v1/metadata</code> endpoint, without <code>match[]</code>, <code>start</code> and <code>end</code>.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-metadata>`_

        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param limit: The maximum number of distinct metrics to return. `0` means no
            limit from the request. The cluster can still truncate the response with
            the `esql.query.result_truncation_max_size` setting.
        :param limit_per_metric: The maximum number of metadata entries to return for
            each metric. `0` means no limit from the request. The cluster can still truncate
            the response with the `esql.query.result_truncation_max_size` setting.
        :param metric: Restricts the response to one metric name.
        """
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/metadata'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/metadata"
        __query: t.Dict[str, t.Any] = {}
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if limit_per_metric is not None:
            __query["limit_per_metric"] = limit_per_metric
        if metric is not None:
            __query["metric"] = metric
        if pretty is not None:
            __query["pretty"] = pretty
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "GET",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.metadata",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def query(
        self,
        *,
        query: str,
        index: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        pretty: t.Optional[bool] = None,
        time: t.Optional[str] = None,
        timeout: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Run a PromQL instant query.</p>
          <p>Evaluate a PromQL expression at a single instant and return vector data.
          The endpoint mirrors the Prometheus <code>/api/v1/query</code> endpoint.</p>
          <p>GET requests send parameters in the query string.
          On Serverless and on Elasticsearch 9.5.0 and later, POST requests send the same parameters as an <code>application/x-www-form-urlencoded</code> body.
          Form-encoded POST requests are accepted only on authenticated TLS connections.
          If you send the same parameter in both the query string and the form body, the API returns <code>400</code> with the standard Elasticsearch error body.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-query>`_

        :param query: The PromQL expression to evaluate.
        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param limit: The maximum number of series to return. `0` means no limit from
            the request. The cluster can still truncate the response at `esql.query.timeseries_result_truncation_max_size`.
        :param time: The evaluation instant, as an RFC 3339 timestamp or Unix time in
            seconds. Defaults to the current time.
        :param timeout: The evaluation timeout, as a number of seconds or a duration
            such as `30s`. It must be positive: `0` is rejected with status code `400`.
            The default and the maximum are the `xpack.prometheus.query.timeout` cluster
            setting. A request can only lower that cap. Set the cluster setting to `-1`
            to remove the default and the maximum; a positive `timeout` is then uncapped.
            When the timeout elapses, the response is `503` with `errorType` `timeout`.
        """
        if query is None:
            raise ValueError("Empty value passed for parameter 'query'")
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/query'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/query"
        __query: t.Dict[str, t.Any] = {}
        if query is not None:
            __query["query"] = query
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if pretty is not None:
            __query["pretty"] = pretty
        if time is not None:
            __query["time"] = time
        if timeout is not None:
            __query["timeout"] = timeout
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.query",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def query_exemplars(
        self,
        *,
        end: str,
        query: str,
        start: str,
        index: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        pretty: t.Optional[bool] = None,
        timeout: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Query Prometheus exemplars.</p>
          <p>Get the exemplars of the series selected by a PromQL expression over a time range.
          The endpoint mirrors the Prometheus <code>/api/v1/query_exemplars</code> endpoint.</p>
          <p>GET requests send parameters in the query string.
          POST requests send the same parameters as an <code>application/x-www-form-urlencoded</code> body.
          Form-encoded POST requests are accepted only on authenticated TLS connections.
          If you send the same parameter in both the query string and the form body, the API returns <code>400</code> with the standard Elasticsearch error body.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch#TODO>`_

        :param end: The end of the range, as an RFC 3339 timestamp or Unix time in seconds.
        :param query: The PromQL expression that selects the series.
        :param start: The start of the range, as an RFC 3339 timestamp or Unix time in
            seconds.
        :param index: An index expression that restricts which metrics indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name. The call also reads `exemplars-*` data streams derived from metrics
            data streams in that scope: for each `metrics-<name>` data stream, it reads
            `exemplars-<name>`. A standalone time-series index, such as `metrics-prod`,
            has no matching exemplars data stream. Privileges must cover those exemplars
            streams as well.
        :param timeout: The evaluation timeout, as a number of seconds or a duration
            such as `30s`. It must be positive: `0` is rejected with status code `400`.
            The default and the maximum are the `xpack.prometheus.query.timeout` cluster
            setting. A request can only lower that cap. Set the cluster setting to `-1`
            to remove the default and the maximum; a positive `timeout` is then uncapped.
            When the timeout elapses, the response is `503` with `errorType` `timeout`.
        """
        if end is None:
            raise ValueError("Empty value passed for parameter 'end'")
        if query is None:
            raise ValueError("Empty value passed for parameter 'query'")
        if start is None:
            raise ValueError("Empty value passed for parameter 'start'")
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/query_exemplars'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/query_exemplars"
        __query: t.Dict[str, t.Any] = {}
        if end is not None:
            __query["end"] = end
        if query is not None:
            __query["query"] = query
        if start is not None:
            __query["start"] = start
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if pretty is not None:
            __query["pretty"] = pretty
        if timeout is not None:
            __query["timeout"] = timeout
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.query_exemplars",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def query_range(
        self,
        *,
        end: str,
        query: str,
        start: str,
        step: str,
        index: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        pretty: t.Optional[bool] = None,
        timeout: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Run a PromQL range query.</p>
          <p>Evaluate a PromQL expression over a time range and return matrix data.
          The endpoint mirrors the Prometheus <code>/api/v1/query_range</code> endpoint.</p>
          <p>GET requests send parameters in the query string.
          On Serverless and on Elasticsearch 9.5.0 and later, POST requests send the same parameters as an <code>application/x-www-form-urlencoded</code> body.
          Form-encoded POST requests are accepted only on authenticated TLS connections.
          If you send the same parameter in both the query string and the form body, the API returns <code>400</code> with the standard Elasticsearch error body.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-query-range>`_

        :param end: The end of the range, as an RFC 3339 timestamp or Unix time in seconds.
        :param query: The PromQL expression to evaluate.
        :param start: The start of the range, as an RFC 3339 timestamp or Unix time in
            seconds.
        :param step: The resolution between samples, as a number of seconds or a duration
            such as `30s` or `1h30m`. If `(end - start) / step` is greater than 11,000,
            or the division overflows, the response is `400` with `errorType` `bad_data`.
        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param limit: The maximum number of series to return. `0` means no limit from
            the request. The cluster can still truncate the response at `esql.query.timeseries_result_truncation_max_size`.
        :param timeout: The evaluation timeout, as a number of seconds or a duration
            such as `30s`. It must be positive: `0` is rejected with status code `400`.
            The default and the maximum are the `xpack.prometheus.query.timeout` cluster
            setting. A request can only lower that cap. Set the cluster setting to `-1`
            to remove the default and the maximum; a positive `timeout` is then uncapped.
            When the timeout elapses, the response is `503` with `errorType` `timeout`.
        """
        if end is None:
            raise ValueError("Empty value passed for parameter 'end'")
        if query is None:
            raise ValueError("Empty value passed for parameter 'query'")
        if start is None:
            raise ValueError("Empty value passed for parameter 'start'")
        if step is None:
            raise ValueError("Empty value passed for parameter 'step'")
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/query_range'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/query_range"
        __query: t.Dict[str, t.Any] = {}
        if end is not None:
            __query["end"] = end
        if query is not None:
            __query["query"] = query
        if start is not None:
            __query["start"] = start
        if step is not None:
            __query["step"] = step
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if pretty is not None:
            __query["pretty"] = pretty
        if timeout is not None:
            __query["timeout"] = timeout
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.query_range",
            path_parts=__path_parts,
        )

    @_rewrite_parameters(
        body_name="write_message",
    )
    @_availability_warning(Stability.EXPERIMENTAL)
    async def remote_write(
        self,
        *,
        write_message: t.Optional[bytes] = None,
        body: t.Optional[bytes] = None,
        dataset: t.Optional[str] = None,
        namespace: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        pretty: t.Optional[bool] = None,
    ) -> TextApiResponse:
        """
        .. raw:: html

          <p>Ingest Prometheus remote write data.</p>
          <p>Index Prometheus time series into metrics data streams.
          The request body is a Prometheus remote write 1.0 message: a protobuf <code>WriteRequest</code> sent with the content type <code>application/x-protobuf</code>, usually snappy-compressed (<code>Content-Encoding: snappy</code>).
          A message that declares another <code>proto</code> parameter in its content type is rejected with <code>415 Unsupported Media Type</code>, so that Prometheus can fall back to remote write 1.0.
          Samples go to the <code>metrics-{dataset}.prometheus-{namespace}</code> data stream.
          In 9.6 and later, exemplars go to the <code>exemplars-{dataset}.prometheus-{namespace}</code> data stream.
          The <code>data_stream_dataset</code> and <code>data_stream_namespace</code> labels of a time series override the dataset and namespace from the path.</p>


        `<https://www.elastic.co/docs/api/elasticsearch/operation/operation-prometheus-remote-write>`_

        :param write_message:
        :param dataset: The data stream dataset. The value is sanitized rather than rejected.
        :param namespace: The data stream namespace. The value is sanitized rather than
            rejected.
        """
        if write_message is None and body is None:
            raise ValueError(
                "Empty value passed for parameters 'write_message' and 'body', one of them should be set."
            )
        elif write_message is not None and body is not None:
            raise ValueError("Cannot set both 'write_message' and 'body'")
        __path_parts: t.Dict[str, str]
        if dataset not in SKIP_IN_PATH and namespace not in SKIP_IN_PATH:
            __path_parts = {"dataset": _quote(dataset), "namespace": _quote(namespace)}
            __path = f'/_prometheus/metrics/{__path_parts["dataset"]}/{__path_parts["namespace"]}/api/v1/write'
        elif dataset not in SKIP_IN_PATH:
            __path_parts = {"dataset": _quote(dataset)}
            __path = f'/_prometheus/metrics/{__path_parts["dataset"]}/api/v1/write'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/write"
        __query: t.Dict[str, t.Any] = {}
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if pretty is not None:
            __query["pretty"] = pretty
        __body = write_message if write_message is not None else body
        __headers = {"accept": "text/plain", "content-type": "application/x-protobuf"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            body=__body,
            endpoint_id="prometheus.remote_write",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def series(
        self,
        *,
        match: t.Sequence[str],
        index: t.Optional[str] = None,
        end: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        limit: t.Optional[int] = None,
        pretty: t.Optional[bool] = None,
        start: t.Optional[str] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Find Prometheus series.</p>
          <p>Get the time series that match the given selectors.
          The endpoint mirrors the Prometheus <code>/api/v1/series</code> endpoint.</p>
          <p>GET requests send parameters in the query string.
          On Serverless and on Elasticsearch 9.5.0 and later, POST requests send the same parameters as an <code>application/x-www-form-urlencoded</code> body.
          Form-encoded POST requests are accepted only on authenticated TLS connections.
          If you send the same parameter in both the query string and the form body, the API returns <code>400</code> with the standard Elasticsearch error body.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-series>`_

        :param match: Repeated series selectors, for example `up{job="prometheus"}`.
            At least one is required.
        :param index: An index expression that restricts which indices are considered,
            for example `metrics-generic.prometheus-*`. If you omit it, the default expression
            `metrics-*` is used. Only indices with `index.mode: time_series` are considered.
            An alias is accepted and index privileges are checked against that alias
            name.
        :param end: The end of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to the current time. On Serverless and on Elasticsearch
            9.7.0 and later, this value is the upper bound of the range. The one-day
            limit is counted back from this value: the endpoint reads the most recent
            day that ends at `end`, or from `start` if `start` is later than one day
            before `end`. The limit does not move `end`. If this value is in the future,
            the limit is counted back from the current time instead. On Elasticsearch
            9.7.0 and later, `esql.query.metrics_info_max_time_range` changes how far
            back from this value is read. To remove the limit, use a setting value of
            `-1`. `esql.query.metrics_info_max_time_range` is not available on Serverless.
        :param limit: The maximum number of series to return. `0` means no limit from
            the request. The cluster can still truncate the response with the `esql.query.result_truncation_max_size`
            setting.
        :param start: The start of the time range, as an RFC 3339 timestamp or Unix time
            in seconds. Defaults to 24 hours before `end`. On Serverless and on Elasticsearch
            9.7.0 and later, this value is the lower bound of the range. If it is at
            most one day before `end`, the endpoint reads from this value. If it is earlier
            than that, the endpoint instead reads from one day before `end`, and the
            response includes a warning. The default of 24 hours before `end` is within
            that limit, so it is read in full. On Elasticsearch 9.7.0 and later, `esql.query.metrics_info_max_time_range`
            changes how far before `end` this value is honored. To remove the limit,
            use a setting value of `-1`. `esql.query.metrics_info_max_time_range` is
            not available on Serverless.
        """
        if match is None:
            raise ValueError("Empty value passed for parameter 'match'")
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/series'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/series"
        __query: t.Dict[str, t.Any] = {}
        if match is not None:
            __query["match[]"] = match
        if end is not None:
            __query["end"] = end
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if limit is not None:
            __query["limit"] = limit
        if pretty is not None:
            __query["pretty"] = pretty
        if start is not None:
            __query["start"] = start
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "POST",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.series",
            path_parts=__path_parts,
        )

    @_rewrite_parameters()
    @_availability_warning(Stability.EXPERIMENTAL)
    async def status_buildinfo(
        self,
        *,
        index: t.Optional[str] = None,
        error_trace: t.Optional[bool] = None,
        filter_path: t.Optional[t.Union[str, t.Sequence[str]]] = None,
        human: t.Optional[bool] = None,
        pretty: t.Optional[bool] = None,
    ) -> ObjectApiResponse[t.Any]:
        """
        .. raw:: html

          <p>Get Prometheus build information.</p>
          <p>Get Elasticsearch build information in the format of the Prometheus <code>/api/v1/status/buildinfo</code> endpoint.
          Prometheus-compatible clients, such as Grafana, call this endpoint to identify the backend and the features it supports.</p>


        `<https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-prometheus-status-buildinfo>`_

        :param index: An index pattern, accepted for consistency with the other Prometheus
            endpoints. The response doesn't depend on it.
        """
        __path_parts: t.Dict[str, str]
        if index not in SKIP_IN_PATH:
            __path_parts = {"index": _quote(index)}
            __path = f'/_prometheus/{__path_parts["index"]}/api/v1/status/buildinfo'
        else:
            __path_parts = {}
            __path = "/_prometheus/api/v1/status/buildinfo"
        __query: t.Dict[str, t.Any] = {}
        if error_trace is not None:
            __query["error_trace"] = error_trace
        if filter_path is not None:
            __query["filter_path"] = filter_path
        if human is not None:
            __query["human"] = human
        if pretty is not None:
            __query["pretty"] = pretty
        __headers = {"accept": "application/json"}
        return await self.perform_request(  # type: ignore[return-value]
            "GET",
            __path,
            params=__query,
            headers=__headers,
            endpoint_id="prometheus.status_buildinfo",
            path_parts=__path_parts,
        )
