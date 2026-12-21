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

from typing import Any, Dict, Literal, Mapping, Sequence, Union

from elastic_transport.client_utils import DEFAULT, DefaultType

from . import Query
from .document_base import InstrumentedField
from .utils import AttrDict

PipeSeparatedFlags = str


class ApostropheTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ArabicNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ArabicStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class AsciiFoldingTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg preserve_original: If `true`, emit both original tokens and
        folded tokens. Defaults to `false`.
    :arg version:
    """

    type: Any
    preserve_original: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        preserve_original: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class BengaliNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class BrazilianStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class BucketCorrelationFunction(AttrDict[Any]):
    """
    :arg count_correlation: (required) The configuration to calculate a
        count correlation. This function is designed for determining the
        correlation of a term value and a given metric.
    """

    count_correlation: Union[
        "BucketCorrelationFunctionCountCorrelation", Dict[str, Any], DefaultType
    ]

    def __init__(
        self,
        *,
        count_correlation: Union[
            "BucketCorrelationFunctionCountCorrelation", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if count_correlation is not DEFAULT:
            kwargs["count_correlation"] = count_correlation
        super().__init__(kwargs)


class BucketCorrelationFunctionCountCorrelation(AttrDict[Any]):
    """
    :arg indicator: (required) The indicator with which to correlate the
        configured `bucket_path` values.
    """

    indicator: Union[
        "BucketCorrelationFunctionCountCorrelationIndicator",
        Dict[str, Any],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        indicator: Union[
            "BucketCorrelationFunctionCountCorrelationIndicator",
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if indicator is not DEFAULT:
            kwargs["indicator"] = indicator
        super().__init__(kwargs)


class BucketCorrelationFunctionCountCorrelationIndicator(AttrDict[Any]):
    """
    :arg doc_count: (required) The total number of documents that
        initially created the expectations. It’s required to be greater
        than or equal to the sum of all values in the buckets_path as this
        is the originating superset of data to which the term values are
        correlated.
    :arg expectations: (required) An array of numbers with which to
        correlate the configured `bucket_path` values. The length of this
        value must always equal the number of buckets returned by the
        `bucket_path`.
    :arg fractions: An array of fractions to use when averaging and
        calculating variance. This should be used if the pre-calculated
        data and the buckets_path have known gaps. The length of
        fractions, if provided, must equal expectations.
    """

    doc_count: Union[int, DefaultType]
    expectations: Union[Sequence[float], DefaultType]
    fractions: Union[Sequence[float], DefaultType]

    def __init__(
        self,
        *,
        doc_count: Union[int, DefaultType] = DEFAULT,
        expectations: Union[Sequence[float], DefaultType] = DEFAULT,
        fractions: Union[Sequence[float], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if doc_count is not DEFAULT:
            kwargs["doc_count"] = doc_count
        if expectations is not DEFAULT:
            kwargs["expectations"] = expectations
        if fractions is not DEFAULT:
            kwargs["fractions"] = fractions
        super().__init__(kwargs)


class CharGroupTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg tokenize_on_chars: (required)
    :arg max_token_length:
    :arg version:
    """

    type: Any
    tokenize_on_chars: Union[Sequence[str], DefaultType]
    max_token_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        tokenize_on_chars: Union[Sequence[str], DefaultType] = DEFAULT,
        max_token_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if tokenize_on_chars is not DEFAULT:
            kwargs["tokenize_on_chars"] = tokenize_on_chars
        if max_token_length is not DEFAULT:
            kwargs["max_token_length"] = max_token_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ChiSquareHeuristic(AttrDict[Any]):
    """
    :arg background_is_superset: (required) Set to `false` if you defined
        a custom background filter that represents a different set of
        documents that you want to compare to.
    :arg include_negatives: (required) Set to `false` to filter out the
        terms that appear less often in the subset than in documents
        outside the subset.
    """

    background_is_superset: Union[bool, DefaultType]
    include_negatives: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        background_is_superset: Union[bool, DefaultType] = DEFAULT,
        include_negatives: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if background_is_superset is not DEFAULT:
            kwargs["background_is_superset"] = background_is_superset
        if include_negatives is not DEFAULT:
            kwargs["include_negatives"] = include_negatives
        super().__init__(kwargs)


class ChunkingSettings(AttrDict[Any]):
    """
    :arg strategy: (required) The chunking strategy: `sentence`, `word`,
        `none` or `recursive`.   * If `strategy` is set to `recursive`,
        you must also specify:  - `max_chunk_size` - either `separators`
        or`separator_group`  Learn more about different chunking
        strategies in the linked documentation. Defaults to `sentence` if
        omitted.
    :arg max_chunk_size: (required) The maximum size of a chunk in words.
        This value cannot be lower than `20` (for `sentence` strategy) or
        `10` (for `word` strategy). This value should not exceed the
        window size for the associated model. Defaults to `250` if
        omitted.
    :arg overlap: The number of overlapping words for chunks. It is
        applicable only to a `word` chunking strategy. This value cannot
        be higher than half the `max_chunk_size` value. Defaults to `100`
        if omitted.
    :arg sentence_overlap: The number of overlapping sentences for chunks.
        It is applicable only for a `sentence` chunking strategy. It can
        be either `1` or `0`. Defaults to `1` if omitted.
    :arg separator_group: Only applicable to the `recursive` strategy and
        required when using it.  Sets a predefined list of separators in
        the saved chunking settings based on the selected text type.
        Values can be `markdown` or `plaintext`.  Using this parameter is
        an alternative to manually specifying a custom `separators` list.
    :arg separators: Only applicable to the `recursive` strategy and
        required when using it.  A list of strings used as possible split
        points when chunking text.  Each string can be a plain string or a
        regular expression (regex) pattern. The system tries each
        separator in order to split the text, starting from the first item
        in the list.  After splitting, it attempts to recombine smaller
        pieces into larger chunks that stay within the `max_chunk_size`
        limit, to reduce the total number of chunks generated.
    """

    strategy: Union[str, DefaultType]
    max_chunk_size: Union[int, DefaultType]
    overlap: Union[int, DefaultType]
    sentence_overlap: Union[int, DefaultType]
    separator_group: Union[str, DefaultType]
    separators: Union[Sequence[str], DefaultType]

    def __init__(
        self,
        *,
        strategy: Union[str, DefaultType] = DEFAULT,
        max_chunk_size: Union[int, DefaultType] = DEFAULT,
        overlap: Union[int, DefaultType] = DEFAULT,
        sentence_overlap: Union[int, DefaultType] = DEFAULT,
        separator_group: Union[str, DefaultType] = DEFAULT,
        separators: Union[Sequence[str], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if strategy is not DEFAULT:
            kwargs["strategy"] = strategy
        if max_chunk_size is not DEFAULT:
            kwargs["max_chunk_size"] = max_chunk_size
        if overlap is not DEFAULT:
            kwargs["overlap"] = overlap
        if sentence_overlap is not DEFAULT:
            kwargs["sentence_overlap"] = sentence_overlap
        if separator_group is not DEFAULT:
            kwargs["separator_group"] = separator_group
        if separators is not DEFAULT:
            kwargs["separators"] = separators
        super().__init__(kwargs)


class CjkBigramTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg ignored_scripts: Array of character scripts for which to disable
        bigrams.
    :arg output_unigrams: If `true`, emit tokens in both bigram and
        unigram form. If `false`, a CJK character is output in unigram
        form when it has no adjacent characters. Defaults to `false`.
    :arg version:
    """

    type: Any
    ignored_scripts: Union[
        Sequence[Literal["han", "hangul", "hiragana", "katakana"]], DefaultType
    ]
    output_unigrams: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        ignored_scripts: Union[
            Sequence[Literal["han", "hangul", "hiragana", "katakana"]], DefaultType
        ] = DEFAULT,
        output_unigrams: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if ignored_scripts is not DEFAULT:
            kwargs["ignored_scripts"] = ignored_scripts
        if output_unigrams is not DEFAULT:
            kwargs["output_unigrams"] = output_unigrams
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class CjkWidthTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ClassicTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ClassicTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_token_length:
    :arg version:
    """

    type: Any
    max_token_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_token_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_token_length is not DEFAULT:
            kwargs["max_token_length"] = max_token_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ClassificationInferenceOptions(AttrDict[Any]):
    """
    :arg num_top_classes: Specifies the number of top class predictions to
        return. Defaults to 0.
    :arg num_top_feature_importance_values: Specifies the maximum number
        of feature importance values per document.
    :arg prediction_field_type: Specifies the type of the predicted field
        to write. Acceptable values are: string, number, boolean. When
        boolean is provided 1.0 is transformed to true and 0.0 to false.
    :arg results_field: The field that is added to incoming documents to
        contain the inference prediction. Defaults to predicted_value.
    :arg top_classes_results_field: Specifies the field to which the top
        classes are written. Defaults to top_classes.
    """

    num_top_classes: Union[int, DefaultType]
    num_top_feature_importance_values: Union[int, DefaultType]
    prediction_field_type: Union[str, DefaultType]
    results_field: Union[str, DefaultType]
    top_classes_results_field: Union[str, DefaultType]

    def __init__(
        self,
        *,
        num_top_classes: Union[int, DefaultType] = DEFAULT,
        num_top_feature_importance_values: Union[int, DefaultType] = DEFAULT,
        prediction_field_type: Union[str, DefaultType] = DEFAULT,
        results_field: Union[str, DefaultType] = DEFAULT,
        top_classes_results_field: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if num_top_classes is not DEFAULT:
            kwargs["num_top_classes"] = num_top_classes
        if num_top_feature_importance_values is not DEFAULT:
            kwargs["num_top_feature_importance_values"] = (
                num_top_feature_importance_values
            )
        if prediction_field_type is not DEFAULT:
            kwargs["prediction_field_type"] = prediction_field_type
        if results_field is not DEFAULT:
            kwargs["results_field"] = results_field
        if top_classes_results_field is not DEFAULT:
            kwargs["top_classes_results_field"] = top_classes_results_field
        super().__init__(kwargs)


class CommonGramsTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg common_words: A list of tokens. The filter generates bigrams for
        these tokens. Also accepts a single token, or a predefined stop
        words list like `_english_`. Either this or the
        `common_words_path` parameter is required.
    :arg common_words_path: Path to a file containing a list of tokens.
        The filter generates bigrams for these tokens. This path must be
        absolute or relative to the `config` location. The file must be
        UTF-8 encoded. Each token in the file must be separated by a line
        break. Either this or the `common_words` parameter is required.
    :arg ignore_case: If `true`, matches for common words matching are
        case-insensitive. Defaults to `false`.
    :arg query_mode: If `true`, the filter excludes the following tokens
        from the output: - Unigrams for common words - Unigrams for terms
        followed by common words Defaults to `false`. We recommend
        enabling this parameter for search analyzers.
    :arg version:
    """

    type: Any
    common_words: Union[str, Sequence[str], DefaultType]
    common_words_path: Union[str, DefaultType]
    ignore_case: Union[bool, DefaultType]
    query_mode: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        common_words: Union[str, Sequence[str], DefaultType] = DEFAULT,
        common_words_path: Union[str, DefaultType] = DEFAULT,
        ignore_case: Union[bool, DefaultType] = DEFAULT,
        query_mode: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if common_words is not DEFAULT:
            kwargs["common_words"] = common_words
        if common_words_path is not DEFAULT:
            kwargs["common_words_path"] = common_words_path
        if ignore_case is not DEFAULT:
            kwargs["ignore_case"] = ignore_case
        if query_mode is not DEFAULT:
            kwargs["query_mode"] = query_mode
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class CommonTermsQuery(AttrDict[Any]):
    """
    :arg query: (required)
    :arg analyzer:
    :arg cutoff_frequency:
    :arg high_freq_operator:
    :arg low_freq_operator:
    :arg minimum_should_match:
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    query: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    cutoff_frequency: Union[float, DefaultType]
    high_freq_operator: Union[Literal["and", "or"], DefaultType]
    low_freq_operator: Union[Literal["and", "or"], DefaultType]
    minimum_should_match: Union[int, str, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        cutoff_frequency: Union[float, DefaultType] = DEFAULT,
        high_freq_operator: Union[Literal["and", "or"], DefaultType] = DEFAULT,
        low_freq_operator: Union[Literal["and", "or"], DefaultType] = DEFAULT,
        minimum_should_match: Union[int, str, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if cutoff_frequency is not DEFAULT:
            kwargs["cutoff_frequency"] = cutoff_frequency
        if high_freq_operator is not DEFAULT:
            kwargs["high_freq_operator"] = high_freq_operator
        if low_freq_operator is not DEFAULT:
            kwargs["low_freq_operator"] = low_freq_operator
        if minimum_should_match is not DEFAULT:
            kwargs["minimum_should_match"] = minimum_should_match
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class ConditionTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg filter: (required) Array of token filters. If a token matches the
        predicate script in the `script` parameter, these filters are
        applied to the token in the order provided.
    :arg script: (required) Predicate script used to apply token filters.
        If a token matches this script, the filters in the `filter`
        parameter are applied to the token.
    :arg version:
    """

    type: Any
    filter: Union[Sequence[str], DefaultType]
    script: Union["Script", Dict[str, Any], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        filter: Union[Sequence[str], DefaultType] = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        if script is not DEFAULT:
            kwargs["script"] = script
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class CoordsGeoBounds(AttrDict[Any]):
    """
    :arg top: (required)
    :arg bottom: (required)
    :arg left: (required)
    :arg right: (required)
    """

    top: Union[float, DefaultType]
    bottom: Union[float, DefaultType]
    left: Union[float, DefaultType]
    right: Union[float, DefaultType]

    def __init__(
        self,
        *,
        top: Union[float, DefaultType] = DEFAULT,
        bottom: Union[float, DefaultType] = DEFAULT,
        left: Union[float, DefaultType] = DEFAULT,
        right: Union[float, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if top is not DEFAULT:
            kwargs["top"] = top
        if bottom is not DEFAULT:
            kwargs["bottom"] = bottom
        if left is not DEFAULT:
            kwargs["left"] = left
        if right is not DEFAULT:
            kwargs["right"] = right
        super().__init__(kwargs)


class CustomCategorizeTextAnalyzer(AttrDict[Any]):
    """
    :arg char_filter:
    :arg tokenizer:
    :arg filter:
    """

    char_filter: Union[
        Sequence[
            Union[
                str,
                Union[
                    "HtmlStripCharFilter",
                    "MappingCharFilter",
                    "PatternReplaceCharFilter",
                    "IcuNormalizationCharFilter",
                    "KuromojiIterationMarkCharFilter",
                ],
            ]
        ],
        Dict[str, Any],
        DefaultType,
    ]
    tokenizer: Union[
        str,
        Union[
            "CharGroupTokenizer",
            "ClassicTokenizer",
            "EdgeNGramTokenizer",
            "KeywordTokenizer",
            "LetterTokenizer",
            "LowercaseTokenizer",
            "NGramTokenizer",
            "PathHierarchyTokenizer",
            "PatternTokenizer",
            "SimplePatternTokenizer",
            "SimplePatternSplitTokenizer",
            "StandardTokenizer",
            "ThaiTokenizer",
            "UaxEmailUrlTokenizer",
            "WhitespaceTokenizer",
            "IcuTokenizer",
            "KuromojiTokenizer",
            "NoriTokenizer",
            "SmartcnTokenizer",
            "SmartcnSentenceTokenizer",
        ],
        Dict[str, Any],
        DefaultType,
    ]
    filter: Union[
        Sequence[
            Union[
                str,
                Union[
                    "ApostropheTokenFilter",
                    "ArabicStemTokenFilter",
                    "ArabicNormalizationTokenFilter",
                    "AsciiFoldingTokenFilter",
                    "BengaliNormalizationTokenFilter",
                    "BrazilianStemTokenFilter",
                    "CjkBigramTokenFilter",
                    "CjkWidthTokenFilter",
                    "ClassicTokenFilter",
                    "CommonGramsTokenFilter",
                    "ConditionTokenFilter",
                    "CzechStemTokenFilter",
                    "DecimalDigitTokenFilter",
                    "DelimitedPayloadTokenFilter",
                    "DutchStemTokenFilter",
                    "EdgeNGramTokenFilter",
                    "ElisionTokenFilter",
                    "FingerprintTokenFilter",
                    "FlattenGraphTokenFilter",
                    "FrenchStemTokenFilter",
                    "GermanNormalizationTokenFilter",
                    "GermanStemTokenFilter",
                    "HindiNormalizationTokenFilter",
                    "HunspellTokenFilter",
                    "HyphenationDecompounderTokenFilter",
                    "IndicNormalizationTokenFilter",
                    "KeepTypesTokenFilter",
                    "KeepWordsTokenFilter",
                    "KeywordMarkerTokenFilter",
                    "KeywordRepeatTokenFilter",
                    "KStemTokenFilter",
                    "LengthTokenFilter",
                    "LimitTokenCountTokenFilter",
                    "LowercaseTokenFilter",
                    "MinHashTokenFilter",
                    "MultiplexerTokenFilter",
                    "NGramTokenFilter",
                    "NoriPartOfSpeechTokenFilter",
                    "PatternCaptureTokenFilter",
                    "PatternReplaceTokenFilter",
                    "PersianNormalizationTokenFilter",
                    "PersianStemTokenFilter",
                    "PorterStemTokenFilter",
                    "PredicateTokenFilter",
                    "RemoveDuplicatesTokenFilter",
                    "ReverseTokenFilter",
                    "RussianStemTokenFilter",
                    "ScandinavianFoldingTokenFilter",
                    "ScandinavianNormalizationTokenFilter",
                    "SerbianNormalizationTokenFilter",
                    "ShingleTokenFilter",
                    "SnowballTokenFilter",
                    "SoraniNormalizationTokenFilter",
                    "StemmerOverrideTokenFilter",
                    "StemmerTokenFilter",
                    "StopTokenFilter",
                    "SynonymGraphTokenFilter",
                    "SynonymTokenFilter",
                    "TrimTokenFilter",
                    "TruncateTokenFilter",
                    "UniqueTokenFilter",
                    "UppercaseTokenFilter",
                    "WordDelimiterGraphTokenFilter",
                    "WordDelimiterTokenFilter",
                    "JaStopTokenFilter",
                    "KuromojiStemmerTokenFilter",
                    "KuromojiReadingFormTokenFilter",
                    "KuromojiPartOfSpeechTokenFilter",
                    "IcuCollationTokenFilter",
                    "IcuFoldingTokenFilter",
                    "IcuNormalizationTokenFilter",
                    "IcuTransformTokenFilter",
                    "PhoneticTokenFilter",
                    "PolishStemTokenFilter",
                    "PolishStopTokenFilter",
                    "DictionaryDecompounderTokenFilter",
                    "SmartcnStopTokenFilter",
                    "SmartcnWordTokenFilter",
                ],
            ]
        ],
        Dict[str, Any],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        char_filter: Union[
            Sequence[
                Union[
                    str,
                    Union[
                        "HtmlStripCharFilter",
                        "MappingCharFilter",
                        "PatternReplaceCharFilter",
                        "IcuNormalizationCharFilter",
                        "KuromojiIterationMarkCharFilter",
                    ],
                ]
            ],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        tokenizer: Union[
            str,
            Union[
                "CharGroupTokenizer",
                "ClassicTokenizer",
                "EdgeNGramTokenizer",
                "KeywordTokenizer",
                "LetterTokenizer",
                "LowercaseTokenizer",
                "NGramTokenizer",
                "PathHierarchyTokenizer",
                "PatternTokenizer",
                "SimplePatternTokenizer",
                "SimplePatternSplitTokenizer",
                "StandardTokenizer",
                "ThaiTokenizer",
                "UaxEmailUrlTokenizer",
                "WhitespaceTokenizer",
                "IcuTokenizer",
                "KuromojiTokenizer",
                "NoriTokenizer",
                "SmartcnTokenizer",
                "SmartcnSentenceTokenizer",
            ],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        filter: Union[
            Sequence[
                Union[
                    str,
                    Union[
                        "ApostropheTokenFilter",
                        "ArabicStemTokenFilter",
                        "ArabicNormalizationTokenFilter",
                        "AsciiFoldingTokenFilter",
                        "BengaliNormalizationTokenFilter",
                        "BrazilianStemTokenFilter",
                        "CjkBigramTokenFilter",
                        "CjkWidthTokenFilter",
                        "ClassicTokenFilter",
                        "CommonGramsTokenFilter",
                        "ConditionTokenFilter",
                        "CzechStemTokenFilter",
                        "DecimalDigitTokenFilter",
                        "DelimitedPayloadTokenFilter",
                        "DutchStemTokenFilter",
                        "EdgeNGramTokenFilter",
                        "ElisionTokenFilter",
                        "FingerprintTokenFilter",
                        "FlattenGraphTokenFilter",
                        "FrenchStemTokenFilter",
                        "GermanNormalizationTokenFilter",
                        "GermanStemTokenFilter",
                        "HindiNormalizationTokenFilter",
                        "HunspellTokenFilter",
                        "HyphenationDecompounderTokenFilter",
                        "IndicNormalizationTokenFilter",
                        "KeepTypesTokenFilter",
                        "KeepWordsTokenFilter",
                        "KeywordMarkerTokenFilter",
                        "KeywordRepeatTokenFilter",
                        "KStemTokenFilter",
                        "LengthTokenFilter",
                        "LimitTokenCountTokenFilter",
                        "LowercaseTokenFilter",
                        "MinHashTokenFilter",
                        "MultiplexerTokenFilter",
                        "NGramTokenFilter",
                        "NoriPartOfSpeechTokenFilter",
                        "PatternCaptureTokenFilter",
                        "PatternReplaceTokenFilter",
                        "PersianNormalizationTokenFilter",
                        "PersianStemTokenFilter",
                        "PorterStemTokenFilter",
                        "PredicateTokenFilter",
                        "RemoveDuplicatesTokenFilter",
                        "ReverseTokenFilter",
                        "RussianStemTokenFilter",
                        "ScandinavianFoldingTokenFilter",
                        "ScandinavianNormalizationTokenFilter",
                        "SerbianNormalizationTokenFilter",
                        "ShingleTokenFilter",
                        "SnowballTokenFilter",
                        "SoraniNormalizationTokenFilter",
                        "StemmerOverrideTokenFilter",
                        "StemmerTokenFilter",
                        "StopTokenFilter",
                        "SynonymGraphTokenFilter",
                        "SynonymTokenFilter",
                        "TrimTokenFilter",
                        "TruncateTokenFilter",
                        "UniqueTokenFilter",
                        "UppercaseTokenFilter",
                        "WordDelimiterGraphTokenFilter",
                        "WordDelimiterTokenFilter",
                        "JaStopTokenFilter",
                        "KuromojiStemmerTokenFilter",
                        "KuromojiReadingFormTokenFilter",
                        "KuromojiPartOfSpeechTokenFilter",
                        "IcuCollationTokenFilter",
                        "IcuFoldingTokenFilter",
                        "IcuNormalizationTokenFilter",
                        "IcuTransformTokenFilter",
                        "PhoneticTokenFilter",
                        "PolishStemTokenFilter",
                        "PolishStopTokenFilter",
                        "DictionaryDecompounderTokenFilter",
                        "SmartcnStopTokenFilter",
                        "SmartcnWordTokenFilter",
                    ],
                ]
            ],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if char_filter is not DEFAULT:
            kwargs["char_filter"] = char_filter
        if tokenizer is not DEFAULT:
            kwargs["tokenizer"] = tokenizer
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        super().__init__(kwargs)


class CzechStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class DecimalDigitTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class DelimitedPayloadTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg delimiter: Character used to separate tokens from payloads.
        Defaults to `|`.
    :arg encoding: Data type for the stored payload.
    :arg version:
    """

    type: Any
    delimiter: Union[str, DefaultType]
    encoding: Union[Literal["int", "float", "identity"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        delimiter: Union[str, DefaultType] = DEFAULT,
        encoding: Union[Literal["int", "float", "identity"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if delimiter is not DEFAULT:
            kwargs["delimiter"] = delimiter
        if encoding is not DEFAULT:
            kwargs["encoding"] = encoding
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class DenseVectorIndexOptions(AttrDict[Any]):
    """
    :arg type: (required) The type of kNN algorithm to use.
    :arg confidence_interval: The confidence interval to use when
        quantizing the vectors. Can be any value between and including
        `0.90` and `1.0` or exactly `0`. When the value is `0`, this
        indicates that dynamic quantiles should be calculated for
        optimized quantization. When between `0.90` and `1.0`, this value
        restricts the values used when calculating the quantization
        thresholds.  For example, a value of `0.95` will only use the
        middle `95%` of the values when calculating the quantization
        thresholds (e.g. the highest and lowest `2.5%` of values will be
        ignored).  Defaults to `1/(dims + 1)` for `int8` quantized vectors
        and `0` for `int4` for dynamic quantile calculation.  Only
        applicable to `int8_hnsw`, `int4_hnsw`, `int8_flat`, and
        `int4_flat` index types.
    :arg ef_construction: The number of candidates to track while
        assembling the list of nearest neighbors for each new node.  Only
        applicable to `hnsw`, `int8_hnsw`, `bbq_hnsw`, and `int4_hnsw`
        index types. Defaults to `100` if omitted.
    :arg m: The number of neighbors each node will be connected to in the
        HNSW graph.  Only applicable to `hnsw`, `int8_hnsw`, `bbq_hnsw`,
        and `int4_hnsw` index types. Defaults to `16` if omitted.
    :arg rescore_vector: The rescore vector options. This is only
        applicable to `bbq_disk`, `bbq_hnsw`, `int4_hnsw`, `int8_hnsw`,
        `bbq_flat`, `int4_flat`, and `int8_flat` index types.
    :arg on_disk_rescore: `true` if vector rescoring should be done on-
        disk  Only applicable to `bbq_disk`, `bbq_hnsw`, `int4_hnsw`,
        `int8_hnsw`
    :arg on_disk_merge: If `true`, direct I/O is used where possible while
        merging the vector data of the field, so that a merge does not
        displace what searches keep in memory. It can be changed with a
        mapping update, which applies to later merges.
    :arg flat_index_threshold: The segment document count threshold below
        which HNSW graph construction is skipped in favor of brute-force
        flat search. `-1` (default) defers to format defaults: `300` for
        `bbq_hnsw`, `150` for `hnsw`, `int8_hnsw`, and `int4_hnsw`. `0`
        always builds the graph. A positive value overrides the format
        default.  Only applicable to `hnsw`, `int8_hnsw`, `int4_hnsw`,
        `bbq_hnsw`, and `bbq_disk` index types. Defaults to `-1` if
        omitted.
    :arg cluster_size: Only applicable to `bbq_disk`. The number of
        vectors per cluster. Must be between 64 and 65536. Defaults to
        `384` if omitted.
    :arg default_visit_percentage: Only applicable to `bbq_disk`. The
        percentage of clusters to visit during search. Must be between 0
        and 100. A value of 0 defaults to using `num_candidates` for
        calculating the visit percentage.
    :arg bits: Only applicable to `bbq_disk`. The number of bits per
        dimension for quantization encoding. Valid values are `1`, `2`,
        `4`, or `7`. When no `rescore_vector` is explicitly set, the
        default oversampling is automatically adjusted based on the bits
        value. This setting can be changed without reindexing. Defaults to
        `1` if omitted.
    :arg precondition: Only applicable to `bbq_disk`. When `true`,
        transforms indexed vectors using a random orthogonal projection
        before quantization, which can improve accuracy when vector
        components are not normally distributed. Cannot be changed after
        the field is created.
    :arg auto_calibrate: Only applicable to `bbq_disk`. When `true`,
        Elasticsearch automatically selects the optimal quantization
        encoding, oversampling factor, and preconditioning for each merged
        segment based on estimated recall characteristics. Cannot be
        changed after the field is created.
    """

    type: Union[
        Literal[
            "bbq_flat",
            "bbq_hnsw",
            "bbq_disk",
            "flat",
            "hnsw",
            "int4_flat",
            "int4_hnsw",
            "int8_flat",
            "int8_hnsw",
        ],
        DefaultType,
    ]
    confidence_interval: Union[float, DefaultType]
    ef_construction: Union[int, DefaultType]
    m: Union[int, DefaultType]
    rescore_vector: Union[
        "DenseVectorIndexOptionsRescoreVector", Dict[str, Any], DefaultType
    ]
    on_disk_rescore: Union[bool, DefaultType]
    on_disk_merge: Union[bool, DefaultType]
    flat_index_threshold: Union[int, DefaultType]
    cluster_size: Union[int, DefaultType]
    default_visit_percentage: Union[float, DefaultType]
    bits: Union[int, DefaultType]
    precondition: Union[bool, DefaultType]
    auto_calibrate: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        type: Union[
            Literal[
                "bbq_flat",
                "bbq_hnsw",
                "bbq_disk",
                "flat",
                "hnsw",
                "int4_flat",
                "int4_hnsw",
                "int8_flat",
                "int8_hnsw",
            ],
            DefaultType,
        ] = DEFAULT,
        confidence_interval: Union[float, DefaultType] = DEFAULT,
        ef_construction: Union[int, DefaultType] = DEFAULT,
        m: Union[int, DefaultType] = DEFAULT,
        rescore_vector: Union[
            "DenseVectorIndexOptionsRescoreVector", Dict[str, Any], DefaultType
        ] = DEFAULT,
        on_disk_rescore: Union[bool, DefaultType] = DEFAULT,
        on_disk_merge: Union[bool, DefaultType] = DEFAULT,
        flat_index_threshold: Union[int, DefaultType] = DEFAULT,
        cluster_size: Union[int, DefaultType] = DEFAULT,
        default_visit_percentage: Union[float, DefaultType] = DEFAULT,
        bits: Union[int, DefaultType] = DEFAULT,
        precondition: Union[bool, DefaultType] = DEFAULT,
        auto_calibrate: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if confidence_interval is not DEFAULT:
            kwargs["confidence_interval"] = confidence_interval
        if ef_construction is not DEFAULT:
            kwargs["ef_construction"] = ef_construction
        if m is not DEFAULT:
            kwargs["m"] = m
        if rescore_vector is not DEFAULT:
            kwargs["rescore_vector"] = rescore_vector
        if on_disk_rescore is not DEFAULT:
            kwargs["on_disk_rescore"] = on_disk_rescore
        if on_disk_merge is not DEFAULT:
            kwargs["on_disk_merge"] = on_disk_merge
        if flat_index_threshold is not DEFAULT:
            kwargs["flat_index_threshold"] = flat_index_threshold
        if cluster_size is not DEFAULT:
            kwargs["cluster_size"] = cluster_size
        if default_visit_percentage is not DEFAULT:
            kwargs["default_visit_percentage"] = default_visit_percentage
        if bits is not DEFAULT:
            kwargs["bits"] = bits
        if precondition is not DEFAULT:
            kwargs["precondition"] = precondition
        if auto_calibrate is not DEFAULT:
            kwargs["auto_calibrate"] = auto_calibrate
        super().__init__(kwargs)


class DenseVectorIndexOptionsRescoreVector(AttrDict[Any]):
    """
    :arg oversample: (required) The oversampling factor to use when
        searching for the nearest neighbor. This is only applicable to the
        quantized formats: `bbq_*`, `int4_*`, and `int8_*`. When provided,
        `oversample * k` vectors will be gathered and then their scores
        will be re-computed with the original vectors.  valid values are
        between `1.0` and `10.0` (inclusive), or `0` exactly to disable
        oversampling.
    """

    oversample: Union[float, DefaultType]

    def __init__(
        self, *, oversample: Union[float, DefaultType] = DEFAULT, **kwargs: Any
    ):
        if oversample is not DEFAULT:
            kwargs["oversample"] = oversample
        super().__init__(kwargs)


class DictionaryDecompounderTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_subword_size: Maximum subword character length. Longer
        subword tokens are excluded from the output. Defaults to `15`.
    :arg min_subword_size: Minimum subword character length. Shorter
        subword tokens are excluded from the output. Defaults to `2`.
    :arg min_word_size: Minimum word character length. Shorter word tokens
        are excluded from the output. Defaults to `5`.
    :arg only_longest_match: If `true`, only include the longest matching
        subword. Defaults to `false`.
    :arg word_list: A list of subwords to look for in the token stream. If
        found, the subword is included in the token output. Either this
        parameter or `word_list_path` must be specified.
    :arg word_list_path: Path to a file that contains a list of subwords
        to find in the token stream. If found, the subword is included in
        the token output. This path must be absolute or relative to the
        config location, and the file must be UTF-8 encoded. Each token in
        the file must be separated by a line break. Either this parameter
        or `word_list` must be specified.
    :arg version:
    """

    type: Any
    max_subword_size: Union[int, DefaultType]
    min_subword_size: Union[int, DefaultType]
    min_word_size: Union[int, DefaultType]
    only_longest_match: Union[bool, DefaultType]
    word_list: Union[Sequence[str], DefaultType]
    word_list_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_subword_size: Union[int, DefaultType] = DEFAULT,
        min_subword_size: Union[int, DefaultType] = DEFAULT,
        min_word_size: Union[int, DefaultType] = DEFAULT,
        only_longest_match: Union[bool, DefaultType] = DEFAULT,
        word_list: Union[Sequence[str], DefaultType] = DEFAULT,
        word_list_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_subword_size is not DEFAULT:
            kwargs["max_subword_size"] = max_subword_size
        if min_subword_size is not DEFAULT:
            kwargs["min_subword_size"] = min_subword_size
        if min_word_size is not DEFAULT:
            kwargs["min_word_size"] = min_word_size
        if only_longest_match is not DEFAULT:
            kwargs["only_longest_match"] = only_longest_match
        if word_list is not DEFAULT:
            kwargs["word_list"] = word_list
        if word_list_path is not DEFAULT:
            kwargs["word_list_path"] = word_list_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class DocValuesConfig(AttrDict[Any]):
    """
    Configuration object for doc values when sub-parameters are needed.

    :arg multi_value: If `false`, the field is treated as single-valued,
        enabling optimized storage. Only has an effect when columnar index
        mode is active. Defaults to `True` if omitted.
    :arg nullability: If `false`, every document must provide a non-null
        value for the field: a document that omits the field, sets it to
        `null`, or supplies only null values (an empty array or an all-
        null array) is rejected at index time. A field that defines
        `null_value` is always exempt, since the configured default
        removes the absence of a value. Only has an effect when columnar
        index mode is active. Defaults to `True` if omitted.
    """

    multi_value: Union[bool, DefaultType]
    nullability: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        multi_value: Union[bool, DefaultType] = DEFAULT,
        nullability: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if multi_value is not DEFAULT:
            kwargs["multi_value"] = multi_value
        if nullability is not DEFAULT:
            kwargs["nullability"] = nullability
        super().__init__(kwargs)


class DutchStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class EdgeNGramTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_gram: Maximum character length of a gram. For custom token
        filters, defaults to `2`. For the built-in edge_ngram filter,
        defaults to `1`.
    :arg min_gram: Minimum character length of a gram. Defaults to `1`.
    :arg side: Indicates whether to truncate tokens from the `front` or
        `back`. Defaults to `front`.
    :arg preserve_original: Emits original token when set to `true`.
        Defaults to `false`.
    :arg version:
    """

    type: Any
    max_gram: Union[int, DefaultType]
    min_gram: Union[int, DefaultType]
    side: Union[Literal["front", "back"], DefaultType]
    preserve_original: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_gram: Union[int, DefaultType] = DEFAULT,
        min_gram: Union[int, DefaultType] = DEFAULT,
        side: Union[Literal["front", "back"], DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_gram is not DEFAULT:
            kwargs["max_gram"] = max_gram
        if min_gram is not DEFAULT:
            kwargs["min_gram"] = min_gram
        if side is not DEFAULT:
            kwargs["side"] = side
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class EdgeNGramTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg custom_token_chars:
    :arg max_gram:
    :arg min_gram:
    :arg token_chars:
    :arg version:
    """

    type: Any
    custom_token_chars: Union[str, DefaultType]
    max_gram: Union[int, DefaultType]
    min_gram: Union[int, DefaultType]
    token_chars: Union[
        Sequence[
            Literal["letter", "digit", "whitespace", "punctuation", "symbol", "custom"]
        ],
        DefaultType,
    ]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        custom_token_chars: Union[str, DefaultType] = DEFAULT,
        max_gram: Union[int, DefaultType] = DEFAULT,
        min_gram: Union[int, DefaultType] = DEFAULT,
        token_chars: Union[
            Sequence[
                Literal[
                    "letter", "digit", "whitespace", "punctuation", "symbol", "custom"
                ]
            ],
            DefaultType,
        ] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if custom_token_chars is not DEFAULT:
            kwargs["custom_token_chars"] = custom_token_chars
        if max_gram is not DEFAULT:
            kwargs["max_gram"] = max_gram
        if min_gram is not DEFAULT:
            kwargs["min_gram"] = min_gram
        if token_chars is not DEFAULT:
            kwargs["token_chars"] = token_chars
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ElisionTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg articles: List of elisions to remove. To be removed, the elision
        must be at the beginning of a token and be immediately followed by
        an apostrophe. Both the elision and apostrophe are removed. Also
        accepts a single elision. For custom `elision` filters, either
        this parameter or `articles_path` must be specified.
    :arg articles_path: Path to a file that contains a list of elisions to
        remove. This path must be absolute or relative to the `config`
        location, and the file must be UTF-8 encoded. Each elision in the
        file must be separated by a line break. To be removed, the elision
        must be at the beginning of a token and be immediately followed by
        an apostrophe. Both the elision and apostrophe are removed. For
        custom `elision` filters, either this parameter or `articles` must
        be specified.
    :arg articles_case: If `true`, elision matching is case insensitive.
        If `false`, elision matching is case sensitive. Defaults to
        `false`.
    :arg version:
    """

    type: Any
    articles: Union[str, Sequence[str], DefaultType]
    articles_path: Union[str, DefaultType]
    articles_case: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        articles: Union[str, Sequence[str], DefaultType] = DEFAULT,
        articles_path: Union[str, DefaultType] = DEFAULT,
        articles_case: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if articles is not DEFAULT:
            kwargs["articles"] = articles
        if articles_path is not DEFAULT:
            kwargs["articles_path"] = articles_path
        if articles_case is not DEFAULT:
            kwargs["articles_case"] = articles_case
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class Embedding(AttrDict[Any]):
    """
    :arg input: (required)
    :arg inference_id:
    :arg timeout:
    """

    input: Union[
        str,
        Union["InferenceString", Sequence["InferenceString"]],
        Sequence[Dict[str, Any]],
        DefaultType,
    ]
    inference_id: Union[str, DefaultType]
    timeout: Any

    def __init__(
        self,
        *,
        input: Union[
            str,
            Union["InferenceString", Sequence["InferenceString"]],
            Sequence[Dict[str, Any]],
            DefaultType,
        ] = DEFAULT,
        inference_id: Union[str, DefaultType] = DEFAULT,
        timeout: Any = DEFAULT,
        **kwargs: Any,
    ):
        if input is not DEFAULT:
            kwargs["input"] = input
        if inference_id is not DEFAULT:
            kwargs["inference_id"] = inference_id
        if timeout is not DEFAULT:
            kwargs["timeout"] = timeout
        super().__init__(kwargs)


class EmptyObject(AttrDict[Any]):
    """
    For empty Class assignments
    """

    def __init__(self, **kwargs: Any):
        super().__init__(kwargs)


class EwmaModelSettings(AttrDict[Any]):
    """
    :arg alpha:
    """

    alpha: Union[float, DefaultType]

    def __init__(self, *, alpha: Union[float, DefaultType] = DEFAULT, **kwargs: Any):
        if alpha is not DEFAULT:
            kwargs["alpha"] = alpha
        super().__init__(kwargs)


class ExtendedBounds(AttrDict[Any]):
    """
    :arg max: Maximum value for the bound.
    :arg min: Minimum value for the bound.
    """

    max: Any
    min: Any

    def __init__(self, *, max: Any = DEFAULT, min: Any = DEFAULT, **kwargs: Any):
        if max is not DEFAULT:
            kwargs["max"] = max
        if min is not DEFAULT:
            kwargs["min"] = min
        super().__init__(kwargs)


class FieldAndFormat(AttrDict[Any]):
    """
    A reference to a field with formatting instructions on how to return
    the value

    :arg field: (required) A wildcard pattern. The request returns values
        for field names matching this pattern.
    :arg format: The format in which the values are returned.
    :arg include_unmapped:
    """

    field: Union[str, InstrumentedField, DefaultType]
    format: Union[str, DefaultType]
    include_unmapped: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        format: Union[str, DefaultType] = DEFAULT,
        include_unmapped: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if format is not DEFAULT:
            kwargs["format"] = format
        if include_unmapped is not DEFAULT:
            kwargs["include_unmapped"] = include_unmapped
        super().__init__(kwargs)


class FieldCollapse(AttrDict[Any]):
    """
    :arg field: (required) The field to collapse the result set on
    :arg inner_hits: The number of inner hits and their sort order
    :arg max_concurrent_group_searches: The number of concurrent requests
        allowed to retrieve the inner_hits per group
    """

    field: Union[str, InstrumentedField, DefaultType]
    inner_hits: Union[
        "InnerHits", Sequence["InnerHits"], Sequence[Dict[str, Any]], DefaultType
    ]
    max_concurrent_group_searches: Union[int, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        inner_hits: Union[
            "InnerHits", Sequence["InnerHits"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        max_concurrent_group_searches: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if inner_hits is not DEFAULT:
            kwargs["inner_hits"] = inner_hits
        if max_concurrent_group_searches is not DEFAULT:
            kwargs["max_concurrent_group_searches"] = max_concurrent_group_searches
        super().__init__(kwargs)


class FieldLookup(AttrDict[Any]):
    """
    :arg id: (required) `id` of the document.
    :arg index: Index from which to retrieve the document.
    :arg path: Name of the field.
    :arg routing: Custom routing value.
    """

    id: Union[str, DefaultType]
    index: Union[str, DefaultType]
    path: Union[str, InstrumentedField, DefaultType]
    routing: Union[str, DefaultType]

    def __init__(
        self,
        *,
        id: Union[str, DefaultType] = DEFAULT,
        index: Union[str, DefaultType] = DEFAULT,
        path: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        routing: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if id is not DEFAULT:
            kwargs["id"] = id
        if index is not DEFAULT:
            kwargs["index"] = index
        if path is not DEFAULT:
            kwargs["path"] = str(path)
        if routing is not DEFAULT:
            kwargs["routing"] = routing
        super().__init__(kwargs)


class FieldSort(AttrDict[Any]):
    """
    :arg missing:
    :arg mode:
    :arg nested:
    :arg order:
    :arg unmapped_type:
    :arg numeric_type:
    :arg format:
    """

    missing: Union[str, int, float, bool, DefaultType]
    mode: Union[Literal["min", "max", "sum", "avg", "median"], DefaultType]
    nested: Union["NestedSortValue", Dict[str, Any], DefaultType]
    order: Union[Literal["asc", "desc"], DefaultType]
    unmapped_type: Union[
        Literal[
            "none",
            "geo_point",
            "geo_shape",
            "ip",
            "binary",
            "keyword",
            "text",
            "search_as_you_type",
            "wildcard",
            "date",
            "date_nanos",
            "boolean",
            "completion",
            "nested",
            "object",
            "passthrough",
            "version",
            "murmur3",
            "token_count",
            "percolator",
            "integer",
            "long",
            "short",
            "byte",
            "float",
            "half_float",
            "scaled_float",
            "double",
            "integer_range",
            "float_range",
            "long_range",
            "double_range",
            "date_range",
            "ip_range",
            "alias",
            "join",
            "rank_feature",
            "rank_features",
            "flattened",
            "shape",
            "histogram",
            "constant_keyword",
            "counted_keyword",
            "aggregate_metric_double",
            "dense_vector",
            "semantic_text",
            "sparse_vector",
            "match_only_text",
            "icu_collation_keyword",
        ],
        DefaultType,
    ]
    numeric_type: Union[Literal["long", "double", "date", "date_nanos"], DefaultType]
    format: Union[str, DefaultType]

    def __init__(
        self,
        *,
        missing: Union[str, int, float, bool, DefaultType] = DEFAULT,
        mode: Union[
            Literal["min", "max", "sum", "avg", "median"], DefaultType
        ] = DEFAULT,
        nested: Union["NestedSortValue", Dict[str, Any], DefaultType] = DEFAULT,
        order: Union[Literal["asc", "desc"], DefaultType] = DEFAULT,
        unmapped_type: Union[
            Literal[
                "none",
                "geo_point",
                "geo_shape",
                "ip",
                "binary",
                "keyword",
                "text",
                "search_as_you_type",
                "wildcard",
                "date",
                "date_nanos",
                "boolean",
                "completion",
                "nested",
                "object",
                "passthrough",
                "version",
                "murmur3",
                "token_count",
                "percolator",
                "integer",
                "long",
                "short",
                "byte",
                "float",
                "half_float",
                "scaled_float",
                "double",
                "integer_range",
                "float_range",
                "long_range",
                "double_range",
                "date_range",
                "ip_range",
                "alias",
                "join",
                "rank_feature",
                "rank_features",
                "flattened",
                "shape",
                "histogram",
                "constant_keyword",
                "counted_keyword",
                "aggregate_metric_double",
                "dense_vector",
                "semantic_text",
                "sparse_vector",
                "match_only_text",
                "icu_collation_keyword",
            ],
            DefaultType,
        ] = DEFAULT,
        numeric_type: Union[
            Literal["long", "double", "date", "date_nanos"], DefaultType
        ] = DEFAULT,
        format: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if missing is not DEFAULT:
            kwargs["missing"] = missing
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if nested is not DEFAULT:
            kwargs["nested"] = nested
        if order is not DEFAULT:
            kwargs["order"] = order
        if unmapped_type is not DEFAULT:
            kwargs["unmapped_type"] = unmapped_type
        if numeric_type is not DEFAULT:
            kwargs["numeric_type"] = numeric_type
        if format is not DEFAULT:
            kwargs["format"] = format
        super().__init__(kwargs)


class FielddataFrequencyFilter(AttrDict[Any]):
    """
    :arg max: (required)
    :arg min: (required)
    :arg min_segment_size: (required)
    """

    max: Union[float, DefaultType]
    min: Union[float, DefaultType]
    min_segment_size: Union[int, DefaultType]

    def __init__(
        self,
        *,
        max: Union[float, DefaultType] = DEFAULT,
        min: Union[float, DefaultType] = DEFAULT,
        min_segment_size: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if max is not DEFAULT:
            kwargs["max"] = max
        if min is not DEFAULT:
            kwargs["min"] = min
        if min_segment_size is not DEFAULT:
            kwargs["min_segment_size"] = min_segment_size
        super().__init__(kwargs)


class FingerprintTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_output_size: Maximum character length, including whitespace,
        of the output token. Defaults to `255`. Concatenated tokens longer
        than this will result in no token output.
    :arg separator: Character to use to concatenate the token stream
        input. Defaults to a space.
    :arg version:
    """

    type: Any
    max_output_size: Union[int, DefaultType]
    separator: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_output_size: Union[int, DefaultType] = DEFAULT,
        separator: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_output_size is not DEFAULT:
            kwargs["max_output_size"] = max_output_size
        if separator is not DEFAULT:
            kwargs["separator"] = separator
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class FlattenGraphTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class FrenchStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class FrequentItemSetsField(AttrDict[Any]):
    """
    :arg field: (required)
    :arg exclude: Values to exclude. Can be regular expression strings or
        arrays of strings of exact terms.
    :arg include: Values to include. Can be regular expression strings or
        arrays of strings of exact terms.
    """

    field: Union[str, InstrumentedField, DefaultType]
    exclude: Union[str, Sequence[str], DefaultType]
    include: Union[str, Sequence[str], "TermsPartition", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        exclude: Union[str, Sequence[str], DefaultType] = DEFAULT,
        include: Union[
            str, Sequence[str], "TermsPartition", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if exclude is not DEFAULT:
            kwargs["exclude"] = exclude
        if include is not DEFAULT:
            kwargs["include"] = include
        super().__init__(kwargs)


class FuzzyQuery(AttrDict[Any]):
    """
    :arg value: (required) Term you wish to find in the provided field.
    :arg max_expansions: Maximum number of variations created. Defaults to
        `50` if omitted.
    :arg prefix_length: Number of beginning characters left unchanged when
        creating expansions.
    :arg rewrite: Number of beginning characters left unchanged when
        creating expansions. Defaults to `constant_score` if omitted.
    :arg transpositions: Indicates whether edits include transpositions of
        two adjacent characters (for example `ab` to `ba`). Defaults to
        `True` if omitted.
    :arg fuzziness: Maximum edit distance allowed for matching.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    value: Union[str, float, bool, DefaultType]
    max_expansions: Union[int, DefaultType]
    prefix_length: Union[int, DefaultType]
    rewrite: Union[str, DefaultType]
    transpositions: Union[bool, DefaultType]
    fuzziness: Union[str, int, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        value: Union[str, float, bool, DefaultType] = DEFAULT,
        max_expansions: Union[int, DefaultType] = DEFAULT,
        prefix_length: Union[int, DefaultType] = DEFAULT,
        rewrite: Union[str, DefaultType] = DEFAULT,
        transpositions: Union[bool, DefaultType] = DEFAULT,
        fuzziness: Union[str, int, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if value is not DEFAULT:
            kwargs["value"] = value
        if max_expansions is not DEFAULT:
            kwargs["max_expansions"] = max_expansions
        if prefix_length is not DEFAULT:
            kwargs["prefix_length"] = prefix_length
        if rewrite is not DEFAULT:
            kwargs["rewrite"] = rewrite
        if transpositions is not DEFAULT:
            kwargs["transpositions"] = transpositions
        if fuzziness is not DEFAULT:
            kwargs["fuzziness"] = fuzziness
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class GeoDistanceSort(AttrDict[Any]):
    """
    :arg _field: The field to use in this query.
    :arg _value: The query value for the field.
    :arg mode:
    :arg distance_type:
    :arg ignore_unmapped:
    :arg order:
    :arg unit:
    :arg nested:
    """

    _field: Union[str, "InstrumentedField", "DefaultType"]
    _value: Union[
        Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str],
        Sequence[Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]],
        Dict[str, Any],
        "DefaultType",
    ]
    mode: Union[Literal["min", "max", "sum", "avg", "median"], DefaultType]
    distance_type: Union[Literal["arc", "plane"], DefaultType]
    ignore_unmapped: Union[bool, DefaultType]
    order: Union[Literal["asc", "desc"], DefaultType]
    unit: Union[
        Literal["in", "ft", "yd", "mi", "nmi", "km", "m", "cm", "mm"], DefaultType
    ]
    nested: Union["NestedSortValue", Dict[str, Any], DefaultType]

    def __init__(
        self,
        _field: Union[str, "InstrumentedField", "DefaultType"] = DEFAULT,
        _value: Union[
            Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str],
            Sequence[
                Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]
            ],
            Dict[str, Any],
            "DefaultType",
        ] = DEFAULT,
        /,
        *,
        mode: Union[
            Literal["min", "max", "sum", "avg", "median"], DefaultType
        ] = DEFAULT,
        distance_type: Union[Literal["arc", "plane"], DefaultType] = DEFAULT,
        ignore_unmapped: Union[bool, DefaultType] = DEFAULT,
        order: Union[Literal["asc", "desc"], DefaultType] = DEFAULT,
        unit: Union[
            Literal["in", "ft", "yd", "mi", "nmi", "km", "m", "cm", "mm"], DefaultType
        ] = DEFAULT,
        nested: Union["NestedSortValue", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if _field is not DEFAULT:
            kwargs[str(_field)] = _value
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if distance_type is not DEFAULT:
            kwargs["distance_type"] = distance_type
        if ignore_unmapped is not DEFAULT:
            kwargs["ignore_unmapped"] = ignore_unmapped
        if order is not DEFAULT:
            kwargs["order"] = order
        if unit is not DEFAULT:
            kwargs["unit"] = unit
        if nested is not DEFAULT:
            kwargs["nested"] = nested
        super().__init__(kwargs)


class GeoGridQuery(AttrDict[Any]):
    """
    :arg geotile:
    :arg geohash:
    :arg geohex:
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    geotile: Union[str, DefaultType]
    geohash: Union[str, DefaultType]
    geohex: Union[str, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        geotile: Union[str, DefaultType] = DEFAULT,
        geohash: Union[str, DefaultType] = DEFAULT,
        geohex: Union[str, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if geotile is not DEFAULT:
            kwargs["geotile"] = geotile
        if geohash is not DEFAULT:
            kwargs["geohash"] = geohash
        if geohex is not DEFAULT:
            kwargs["geohex"] = geohex
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class GeoHashLocation(AttrDict[Any]):
    """
    :arg geohash: (required)
    """

    geohash: Union[str, DefaultType]

    def __init__(self, *, geohash: Union[str, DefaultType] = DEFAULT, **kwargs: Any):
        if geohash is not DEFAULT:
            kwargs["geohash"] = geohash
        super().__init__(kwargs)


class GeoLinePoint(AttrDict[Any]):
    """
    :arg field: (required) The name of the geo_point field.
    """

    field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        super().__init__(kwargs)


class GeoLineSort(AttrDict[Any]):
    """
    :arg field: (required) The name of the numeric field to use as the
        sort key for ordering the points.
    """

    field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        super().__init__(kwargs)


class GeoPolygonPoints(AttrDict[Any]):
    """
    :arg points: (required)
    """

    points: Union[
        Sequence[Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]],
        Dict[str, Any],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        points: Union[
            Sequence[
                Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]
            ],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if points is not DEFAULT:
            kwargs["points"] = points
        super().__init__(kwargs)


class GeoShapeFieldQuery(AttrDict[Any]):
    """
    :arg shape:
    :arg indexed_shape: Query using an indexed shape retrieved from the
        the specified document and path.
    :arg relation: Spatial relation operator used to search a geo field.
        Defaults to `intersects` if omitted.
    """

    shape: Any
    indexed_shape: Union["FieldLookup", Dict[str, Any], DefaultType]
    relation: Union[
        Literal["intersects", "disjoint", "within", "contains"], DefaultType
    ]

    def __init__(
        self,
        *,
        shape: Any = DEFAULT,
        indexed_shape: Union["FieldLookup", Dict[str, Any], DefaultType] = DEFAULT,
        relation: Union[
            Literal["intersects", "disjoint", "within", "contains"], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if shape is not DEFAULT:
            kwargs["shape"] = shape
        if indexed_shape is not DEFAULT:
            kwargs["indexed_shape"] = indexed_shape
        if relation is not DEFAULT:
            kwargs["relation"] = relation
        super().__init__(kwargs)


class GermanNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class GermanStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class GoogleNormalizedDistanceHeuristic(AttrDict[Any]):
    """
    :arg background_is_superset: Set to `false` if you defined a custom
        background filter that represents a different set of documents
        that you want to compare to.
    """

    background_is_superset: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        background_is_superset: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if background_is_superset is not DEFAULT:
            kwargs["background_is_superset"] = background_is_superset
        super().__init__(kwargs)


class HdrMethod(AttrDict[Any]):
    """
    :arg number_of_significant_value_digits: Specifies the resolution of
        values for the histogram in number of significant digits.
    """

    number_of_significant_value_digits: Union[int, DefaultType]

    def __init__(
        self,
        *,
        number_of_significant_value_digits: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if number_of_significant_value_digits is not DEFAULT:
            kwargs["number_of_significant_value_digits"] = (
                number_of_significant_value_digits
            )
        super().__init__(kwargs)


class Highlight(AttrDict[Any]):
    """
    :arg fields: (required) The fields to retrieve highlights for. You can
        use wildcards to specify fields. Elasticsearch highlights the
        fields in the order that they are sent, but JSON objects are
        unordered. To be explicit about the order in which the fields are
        highlighted, specify the fields as an array of objects with one
        field each.
    :arg encoder:
    :arg type:
    :arg boundary_chars: A string that contains each boundary character.
        Defaults to `.,!? \t\n` if omitted.
    :arg boundary_max_scan: How far to scan for boundary characters.
        Defaults to `20` if omitted.
    :arg boundary_scanner: Specifies how to break the highlighted
        fragments: chars, sentence, or word. Only valid for the unified
        and fvh highlighters. Defaults to `sentence` for the `unified`
        highlighter. Defaults to `chars` for the `fvh` highlighter.
    :arg boundary_scanner_locale: Controls which locale is used to search
        for sentence and word boundaries. This parameter takes a form of a
        language tag, for example: `"en-US"`, `"fr-FR"`, `"ja-JP"`.
        Defaults to `Locale.ROOT` if omitted.
    :arg force_source:
    :arg fragmenter: Specifies how text should be broken up in highlight
        snippets: `simple` or `span`. Only valid for the `plain`
        highlighter. Defaults to `span` if omitted.
    :arg fragment_size: The size of the highlighted fragment in
        characters. Defaults to `100` if omitted.
    :arg highlight_filter:
    :arg highlight_query: Highlight matches for a query other than the
        search query. This is especially useful if you use a rescore query
        because those are not taken into account by highlighting by
        default.
    :arg max_fragment_length:
    :arg max_analyzed_offset: If set to a non-negative value, highlighting
        stops at this defined maximum limit. The rest of the text is not
        processed, thus not highlighted and no error is returned The
        `max_analyzed_offset` query setting does not override the
        `index.highlight.max_analyzed_offset` setting, which prevails when
        it’s set to lower value than the query setting.
    :arg no_match_size: The amount of text you want to return from the
        beginning of the field if there are no matching fragments to
        highlight.
    :arg number_of_fragments: The maximum number of fragments to return.
        If the number of fragments is set to `0`, no fragments are
        returned. Instead, the entire field contents are highlighted and
        returned. This can be handy when you need to highlight short texts
        such as a title or address, but fragmentation is not required. If
        `number_of_fragments` is `0`, `fragment_size` is ignored. Defaults
        to `5` if omitted.
    :arg options:
    :arg order: Sorts highlighted fragments by score when set to `score`.
        By default, fragments will be output in the order they appear in
        the field (order: `none`). Setting this option to `score` will
        output the most relevant fragments first. Each highlighter applies
        its own logic to compute relevancy scores. Defaults to `none` if
        omitted.
    :arg phrase_limit: Controls the number of matching phrases in a
        document that are considered. Prevents the `fvh` highlighter from
        analyzing too many phrases and consuming too much memory. When
        using `matched_fields`, `phrase_limit` phrases per matched field
        are considered. Raising the limit increases query time and
        consumes more memory. Only supported by the `fvh` highlighter.
        Defaults to `256` if omitted.
    :arg post_tags: Use in conjunction with `pre_tags` to define the HTML
        tags to use for the highlighted text. By default, highlighted text
        is wrapped in `<em>` and `</em>` tags.
    :arg pre_tags: Use in conjunction with `post_tags` to define the HTML
        tags to use for the highlighted text. By default, highlighted text
        is wrapped in `<em>` and `</em>` tags.
    :arg require_field_match: By default, only fields that contains a
        query match are highlighted. Set to `false` to highlight all
        fields. Defaults to `True` if omitted.
    :arg tags_schema: Set to `styled` to use the built-in tag schema.
    """

    fields: Union[
        Mapping[Union[str, InstrumentedField], "HighlightField"],
        Sequence[Mapping[Union[str, InstrumentedField], "HighlightField"]],
        Dict[str, Any],
        DefaultType,
    ]
    encoder: Union[Literal["default", "html"], DefaultType]
    type: Union[Literal["plain", "fvh", "unified"], DefaultType]
    boundary_chars: Union[str, DefaultType]
    boundary_max_scan: Union[int, DefaultType]
    boundary_scanner: Union[Literal["chars", "sentence", "word"], DefaultType]
    boundary_scanner_locale: Union[str, DefaultType]
    force_source: Union[bool, DefaultType]
    fragmenter: Union[Literal["simple", "span"], DefaultType]
    fragment_size: Union[int, DefaultType]
    highlight_filter: Union[bool, DefaultType]
    highlight_query: Union[Query, DefaultType]
    max_fragment_length: Union[int, DefaultType]
    max_analyzed_offset: Union[int, DefaultType]
    no_match_size: Union[int, DefaultType]
    number_of_fragments: Union[int, DefaultType]
    options: Union[Mapping[str, Any], DefaultType]
    order: Union[Literal["none", "score"], DefaultType]
    phrase_limit: Union[int, DefaultType]
    post_tags: Union[Sequence[str], DefaultType]
    pre_tags: Union[Sequence[str], DefaultType]
    require_field_match: Union[bool, DefaultType]
    tags_schema: Union[Literal["styled"], DefaultType]

    def __init__(
        self,
        *,
        fields: Union[
            Mapping[Union[str, InstrumentedField], "HighlightField"],
            Sequence[Mapping[Union[str, InstrumentedField], "HighlightField"]],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        encoder: Union[Literal["default", "html"], DefaultType] = DEFAULT,
        type: Union[Literal["plain", "fvh", "unified"], DefaultType] = DEFAULT,
        boundary_chars: Union[str, DefaultType] = DEFAULT,
        boundary_max_scan: Union[int, DefaultType] = DEFAULT,
        boundary_scanner: Union[
            Literal["chars", "sentence", "word"], DefaultType
        ] = DEFAULT,
        boundary_scanner_locale: Union[str, DefaultType] = DEFAULT,
        force_source: Union[bool, DefaultType] = DEFAULT,
        fragmenter: Union[Literal["simple", "span"], DefaultType] = DEFAULT,
        fragment_size: Union[int, DefaultType] = DEFAULT,
        highlight_filter: Union[bool, DefaultType] = DEFAULT,
        highlight_query: Union[Query, DefaultType] = DEFAULT,
        max_fragment_length: Union[int, DefaultType] = DEFAULT,
        max_analyzed_offset: Union[int, DefaultType] = DEFAULT,
        no_match_size: Union[int, DefaultType] = DEFAULT,
        number_of_fragments: Union[int, DefaultType] = DEFAULT,
        options: Union[Mapping[str, Any], DefaultType] = DEFAULT,
        order: Union[Literal["none", "score"], DefaultType] = DEFAULT,
        phrase_limit: Union[int, DefaultType] = DEFAULT,
        post_tags: Union[Sequence[str], DefaultType] = DEFAULT,
        pre_tags: Union[Sequence[str], DefaultType] = DEFAULT,
        require_field_match: Union[bool, DefaultType] = DEFAULT,
        tags_schema: Union[Literal["styled"], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if fields is not DEFAULT:
            kwargs["fields"] = str(fields)
        if encoder is not DEFAULT:
            kwargs["encoder"] = encoder
        if type is not DEFAULT:
            kwargs["type"] = type
        if boundary_chars is not DEFAULT:
            kwargs["boundary_chars"] = boundary_chars
        if boundary_max_scan is not DEFAULT:
            kwargs["boundary_max_scan"] = boundary_max_scan
        if boundary_scanner is not DEFAULT:
            kwargs["boundary_scanner"] = boundary_scanner
        if boundary_scanner_locale is not DEFAULT:
            kwargs["boundary_scanner_locale"] = boundary_scanner_locale
        if force_source is not DEFAULT:
            kwargs["force_source"] = force_source
        if fragmenter is not DEFAULT:
            kwargs["fragmenter"] = fragmenter
        if fragment_size is not DEFAULT:
            kwargs["fragment_size"] = fragment_size
        if highlight_filter is not DEFAULT:
            kwargs["highlight_filter"] = highlight_filter
        if highlight_query is not DEFAULT:
            kwargs["highlight_query"] = highlight_query
        if max_fragment_length is not DEFAULT:
            kwargs["max_fragment_length"] = max_fragment_length
        if max_analyzed_offset is not DEFAULT:
            kwargs["max_analyzed_offset"] = max_analyzed_offset
        if no_match_size is not DEFAULT:
            kwargs["no_match_size"] = no_match_size
        if number_of_fragments is not DEFAULT:
            kwargs["number_of_fragments"] = number_of_fragments
        if options is not DEFAULT:
            kwargs["options"] = options
        if order is not DEFAULT:
            kwargs["order"] = order
        if phrase_limit is not DEFAULT:
            kwargs["phrase_limit"] = phrase_limit
        if post_tags is not DEFAULT:
            kwargs["post_tags"] = post_tags
        if pre_tags is not DEFAULT:
            kwargs["pre_tags"] = pre_tags
        if require_field_match is not DEFAULT:
            kwargs["require_field_match"] = require_field_match
        if tags_schema is not DEFAULT:
            kwargs["tags_schema"] = tags_schema
        super().__init__(kwargs)


class HighlightField(AttrDict[Any]):
    """
    :arg fragment_offset:
    :arg matched_fields:
    :arg type:
    :arg boundary_chars: A string that contains each boundary character.
        Defaults to `.,!? \t\n` if omitted.
    :arg boundary_max_scan: How far to scan for boundary characters.
        Defaults to `20` if omitted.
    :arg boundary_scanner: Specifies how to break the highlighted
        fragments: chars, sentence, or word. Only valid for the unified
        and fvh highlighters. Defaults to `sentence` for the `unified`
        highlighter. Defaults to `chars` for the `fvh` highlighter.
    :arg boundary_scanner_locale: Controls which locale is used to search
        for sentence and word boundaries. This parameter takes a form of a
        language tag, for example: `"en-US"`, `"fr-FR"`, `"ja-JP"`.
        Defaults to `Locale.ROOT` if omitted.
    :arg force_source:
    :arg fragmenter: Specifies how text should be broken up in highlight
        snippets: `simple` or `span`. Only valid for the `plain`
        highlighter. Defaults to `span` if omitted.
    :arg fragment_size: The size of the highlighted fragment in
        characters. Defaults to `100` if omitted.
    :arg highlight_filter:
    :arg highlight_query: Highlight matches for a query other than the
        search query. This is especially useful if you use a rescore query
        because those are not taken into account by highlighting by
        default.
    :arg max_fragment_length:
    :arg max_analyzed_offset: If set to a non-negative value, highlighting
        stops at this defined maximum limit. The rest of the text is not
        processed, thus not highlighted and no error is returned The
        `max_analyzed_offset` query setting does not override the
        `index.highlight.max_analyzed_offset` setting, which prevails when
        it’s set to lower value than the query setting.
    :arg no_match_size: The amount of text you want to return from the
        beginning of the field if there are no matching fragments to
        highlight.
    :arg number_of_fragments: The maximum number of fragments to return.
        If the number of fragments is set to `0`, no fragments are
        returned. Instead, the entire field contents are highlighted and
        returned. This can be handy when you need to highlight short texts
        such as a title or address, but fragmentation is not required. If
        `number_of_fragments` is `0`, `fragment_size` is ignored. Defaults
        to `5` if omitted.
    :arg options:
    :arg order: Sorts highlighted fragments by score when set to `score`.
        By default, fragments will be output in the order they appear in
        the field (order: `none`). Setting this option to `score` will
        output the most relevant fragments first. Each highlighter applies
        its own logic to compute relevancy scores. Defaults to `none` if
        omitted.
    :arg phrase_limit: Controls the number of matching phrases in a
        document that are considered. Prevents the `fvh` highlighter from
        analyzing too many phrases and consuming too much memory. When
        using `matched_fields`, `phrase_limit` phrases per matched field
        are considered. Raising the limit increases query time and
        consumes more memory. Only supported by the `fvh` highlighter.
        Defaults to `256` if omitted.
    :arg post_tags: Use in conjunction with `pre_tags` to define the HTML
        tags to use for the highlighted text. By default, highlighted text
        is wrapped in `<em>` and `</em>` tags.
    :arg pre_tags: Use in conjunction with `post_tags` to define the HTML
        tags to use for the highlighted text. By default, highlighted text
        is wrapped in `<em>` and `</em>` tags.
    :arg require_field_match: By default, only fields that contains a
        query match are highlighted. Set to `false` to highlight all
        fields. Defaults to `True` if omitted.
    :arg tags_schema: Set to `styled` to use the built-in tag schema.
    """

    fragment_offset: Union[int, DefaultType]
    matched_fields: Union[
        Union[str, InstrumentedField],
        Sequence[Union[str, InstrumentedField]],
        DefaultType,
    ]
    type: Union[Literal["plain", "fvh", "unified"], DefaultType]
    boundary_chars: Union[str, DefaultType]
    boundary_max_scan: Union[int, DefaultType]
    boundary_scanner: Union[Literal["chars", "sentence", "word"], DefaultType]
    boundary_scanner_locale: Union[str, DefaultType]
    force_source: Union[bool, DefaultType]
    fragmenter: Union[Literal["simple", "span"], DefaultType]
    fragment_size: Union[int, DefaultType]
    highlight_filter: Union[bool, DefaultType]
    highlight_query: Union[Query, DefaultType]
    max_fragment_length: Union[int, DefaultType]
    max_analyzed_offset: Union[int, DefaultType]
    no_match_size: Union[int, DefaultType]
    number_of_fragments: Union[int, DefaultType]
    options: Union[Mapping[str, Any], DefaultType]
    order: Union[Literal["none", "score"], DefaultType]
    phrase_limit: Union[int, DefaultType]
    post_tags: Union[Sequence[str], DefaultType]
    pre_tags: Union[Sequence[str], DefaultType]
    require_field_match: Union[bool, DefaultType]
    tags_schema: Union[Literal["styled"], DefaultType]

    def __init__(
        self,
        *,
        fragment_offset: Union[int, DefaultType] = DEFAULT,
        matched_fields: Union[
            Union[str, InstrumentedField],
            Sequence[Union[str, InstrumentedField]],
            DefaultType,
        ] = DEFAULT,
        type: Union[Literal["plain", "fvh", "unified"], DefaultType] = DEFAULT,
        boundary_chars: Union[str, DefaultType] = DEFAULT,
        boundary_max_scan: Union[int, DefaultType] = DEFAULT,
        boundary_scanner: Union[
            Literal["chars", "sentence", "word"], DefaultType
        ] = DEFAULT,
        boundary_scanner_locale: Union[str, DefaultType] = DEFAULT,
        force_source: Union[bool, DefaultType] = DEFAULT,
        fragmenter: Union[Literal["simple", "span"], DefaultType] = DEFAULT,
        fragment_size: Union[int, DefaultType] = DEFAULT,
        highlight_filter: Union[bool, DefaultType] = DEFAULT,
        highlight_query: Union[Query, DefaultType] = DEFAULT,
        max_fragment_length: Union[int, DefaultType] = DEFAULT,
        max_analyzed_offset: Union[int, DefaultType] = DEFAULT,
        no_match_size: Union[int, DefaultType] = DEFAULT,
        number_of_fragments: Union[int, DefaultType] = DEFAULT,
        options: Union[Mapping[str, Any], DefaultType] = DEFAULT,
        order: Union[Literal["none", "score"], DefaultType] = DEFAULT,
        phrase_limit: Union[int, DefaultType] = DEFAULT,
        post_tags: Union[Sequence[str], DefaultType] = DEFAULT,
        pre_tags: Union[Sequence[str], DefaultType] = DEFAULT,
        require_field_match: Union[bool, DefaultType] = DEFAULT,
        tags_schema: Union[Literal["styled"], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if fragment_offset is not DEFAULT:
            kwargs["fragment_offset"] = fragment_offset
        if matched_fields is not DEFAULT:
            kwargs["matched_fields"] = str(matched_fields)
        if type is not DEFAULT:
            kwargs["type"] = type
        if boundary_chars is not DEFAULT:
            kwargs["boundary_chars"] = boundary_chars
        if boundary_max_scan is not DEFAULT:
            kwargs["boundary_max_scan"] = boundary_max_scan
        if boundary_scanner is not DEFAULT:
            kwargs["boundary_scanner"] = boundary_scanner
        if boundary_scanner_locale is not DEFAULT:
            kwargs["boundary_scanner_locale"] = boundary_scanner_locale
        if force_source is not DEFAULT:
            kwargs["force_source"] = force_source
        if fragmenter is not DEFAULT:
            kwargs["fragmenter"] = fragmenter
        if fragment_size is not DEFAULT:
            kwargs["fragment_size"] = fragment_size
        if highlight_filter is not DEFAULT:
            kwargs["highlight_filter"] = highlight_filter
        if highlight_query is not DEFAULT:
            kwargs["highlight_query"] = highlight_query
        if max_fragment_length is not DEFAULT:
            kwargs["max_fragment_length"] = max_fragment_length
        if max_analyzed_offset is not DEFAULT:
            kwargs["max_analyzed_offset"] = max_analyzed_offset
        if no_match_size is not DEFAULT:
            kwargs["no_match_size"] = no_match_size
        if number_of_fragments is not DEFAULT:
            kwargs["number_of_fragments"] = number_of_fragments
        if options is not DEFAULT:
            kwargs["options"] = options
        if order is not DEFAULT:
            kwargs["order"] = order
        if phrase_limit is not DEFAULT:
            kwargs["phrase_limit"] = phrase_limit
        if post_tags is not DEFAULT:
            kwargs["post_tags"] = post_tags
        if pre_tags is not DEFAULT:
            kwargs["pre_tags"] = pre_tags
        if require_field_match is not DEFAULT:
            kwargs["require_field_match"] = require_field_match
        if tags_schema is not DEFAULT:
            kwargs["tags_schema"] = tags_schema
        super().__init__(kwargs)


class HindiNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class HoltLinearModelSettings(AttrDict[Any]):
    """
    :arg alpha:
    :arg beta:
    """

    alpha: Union[float, DefaultType]
    beta: Union[float, DefaultType]

    def __init__(
        self,
        *,
        alpha: Union[float, DefaultType] = DEFAULT,
        beta: Union[float, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if alpha is not DEFAULT:
            kwargs["alpha"] = alpha
        if beta is not DEFAULT:
            kwargs["beta"] = beta
        super().__init__(kwargs)


class HoltWintersModelSettings(AttrDict[Any]):
    """
    :arg alpha:
    :arg beta:
    :arg gamma:
    :arg pad:
    :arg period:
    :arg type:
    """

    alpha: Union[float, DefaultType]
    beta: Union[float, DefaultType]
    gamma: Union[float, DefaultType]
    pad: Union[bool, DefaultType]
    period: Union[int, DefaultType]
    type: Union[Literal["add", "mult"], DefaultType]

    def __init__(
        self,
        *,
        alpha: Union[float, DefaultType] = DEFAULT,
        beta: Union[float, DefaultType] = DEFAULT,
        gamma: Union[float, DefaultType] = DEFAULT,
        pad: Union[bool, DefaultType] = DEFAULT,
        period: Union[int, DefaultType] = DEFAULT,
        type: Union[Literal["add", "mult"], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if alpha is not DEFAULT:
            kwargs["alpha"] = alpha
        if beta is not DEFAULT:
            kwargs["beta"] = beta
        if gamma is not DEFAULT:
            kwargs["gamma"] = gamma
        if pad is not DEFAULT:
            kwargs["pad"] = pad
        if period is not DEFAULT:
            kwargs["period"] = period
        if type is not DEFAULT:
            kwargs["type"] = type
        super().__init__(kwargs)


class HtmlStripCharFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg escaped_tags:
    :arg version:
    """

    type: Any
    escaped_tags: Union[Sequence[str], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        escaped_tags: Union[Sequence[str], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if escaped_tags is not DEFAULT:
            kwargs["escaped_tags"] = escaped_tags
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class HunspellTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg locale: (required) Locale directory used to specify the `.aff`
        and `.dic` files for a Hunspell dictionary.
    :arg dedup: If `true`, duplicate tokens are removed from the filter’s
        output. Defaults to `true`.
    :arg dictionary: One or more `.dic` files (e.g, `en_US.dic`,
        my_custom.dic) to use for the Hunspell dictionary. By default, the
        `hunspell` filter uses all `.dic` files in the
        `<$ES_PATH_CONF>/hunspell/<locale>` directory specified using the
        `lang`, `language`, or `locale` parameter.
    :arg longest_only: If `true`, only the longest stemmed version of each
        token is included in the output. If `false`, all stemmed versions
        of the token are included. Defaults to `false`.
    :arg version:
    """

    type: Any
    locale: Union[str, DefaultType]
    dedup: Union[bool, DefaultType]
    dictionary: Union[str, DefaultType]
    longest_only: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        locale: Union[str, DefaultType] = DEFAULT,
        dedup: Union[bool, DefaultType] = DEFAULT,
        dictionary: Union[str, DefaultType] = DEFAULT,
        longest_only: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if locale is not DEFAULT:
            kwargs["locale"] = locale
        if dedup is not DEFAULT:
            kwargs["dedup"] = dedup
        if dictionary is not DEFAULT:
            kwargs["dictionary"] = dictionary
        if longest_only is not DEFAULT:
            kwargs["longest_only"] = longest_only
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class HyphenationDecompounderTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg hyphenation_patterns_path: (required) Path to an Apache FOP
        (Formatting Objects Processor) XML hyphenation pattern file. This
        path must be absolute or relative to the `config` location. Only
        FOP v1.2 compatible files are supported.
    :arg no_sub_matches: If `true`, do not match sub tokens in tokens that
        are in the word list. Defaults to `false`.
    :arg no_overlapping_matches: If `true`, do not allow overlapping
        tokens. Defaults to `false`.
    :arg max_subword_size: Maximum subword character length. Longer
        subword tokens are excluded from the output. Defaults to `15`.
    :arg min_subword_size: Minimum subword character length. Shorter
        subword tokens are excluded from the output. Defaults to `2`.
    :arg min_word_size: Minimum word character length. Shorter word tokens
        are excluded from the output. Defaults to `5`.
    :arg only_longest_match: If `true`, only include the longest matching
        subword. Defaults to `false`.
    :arg word_list: A list of subwords to look for in the token stream. If
        found, the subword is included in the token output. Either this
        parameter or `word_list_path` must be specified.
    :arg word_list_path: Path to a file that contains a list of subwords
        to find in the token stream. If found, the subword is included in
        the token output. This path must be absolute or relative to the
        config location, and the file must be UTF-8 encoded. Each token in
        the file must be separated by a line break. Either this parameter
        or `word_list` must be specified.
    :arg version:
    """

    type: Any
    hyphenation_patterns_path: Union[str, DefaultType]
    no_sub_matches: Union[bool, DefaultType]
    no_overlapping_matches: Union[bool, DefaultType]
    max_subword_size: Union[int, DefaultType]
    min_subword_size: Union[int, DefaultType]
    min_word_size: Union[int, DefaultType]
    only_longest_match: Union[bool, DefaultType]
    word_list: Union[Sequence[str], DefaultType]
    word_list_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        hyphenation_patterns_path: Union[str, DefaultType] = DEFAULT,
        no_sub_matches: Union[bool, DefaultType] = DEFAULT,
        no_overlapping_matches: Union[bool, DefaultType] = DEFAULT,
        max_subword_size: Union[int, DefaultType] = DEFAULT,
        min_subword_size: Union[int, DefaultType] = DEFAULT,
        min_word_size: Union[int, DefaultType] = DEFAULT,
        only_longest_match: Union[bool, DefaultType] = DEFAULT,
        word_list: Union[Sequence[str], DefaultType] = DEFAULT,
        word_list_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if hyphenation_patterns_path is not DEFAULT:
            kwargs["hyphenation_patterns_path"] = hyphenation_patterns_path
        if no_sub_matches is not DEFAULT:
            kwargs["no_sub_matches"] = no_sub_matches
        if no_overlapping_matches is not DEFAULT:
            kwargs["no_overlapping_matches"] = no_overlapping_matches
        if max_subword_size is not DEFAULT:
            kwargs["max_subword_size"] = max_subword_size
        if min_subword_size is not DEFAULT:
            kwargs["min_subword_size"] = min_subword_size
        if min_word_size is not DEFAULT:
            kwargs["min_word_size"] = min_word_size
        if only_longest_match is not DEFAULT:
            kwargs["only_longest_match"] = only_longest_match
        if word_list is not DEFAULT:
            kwargs["word_list"] = word_list
        if word_list_path is not DEFAULT:
            kwargs["word_list_path"] = word_list_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuCollationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg alternate:
    :arg caseFirst:
    :arg caseLevel:
    :arg country:
    :arg decomposition:
    :arg hiraganaQuaternaryMode:
    :arg language:
    :arg numeric:
    :arg rules:
    :arg strength:
    :arg variableTop:
    :arg variant:
    :arg version:
    """

    type: Any
    alternate: Union[Literal["shifted", "non-ignorable"], DefaultType]
    caseFirst: Union[Literal["lower", "upper"], DefaultType]
    caseLevel: Union[bool, DefaultType]
    country: Union[str, DefaultType]
    decomposition: Union[Literal["no", "identical"], DefaultType]
    hiraganaQuaternaryMode: Union[bool, DefaultType]
    language: Union[str, DefaultType]
    numeric: Union[bool, DefaultType]
    rules: Union[str, DefaultType]
    strength: Union[
        Literal["primary", "secondary", "tertiary", "quaternary", "identical"],
        DefaultType,
    ]
    variableTop: Union[str, DefaultType]
    variant: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        alternate: Union[Literal["shifted", "non-ignorable"], DefaultType] = DEFAULT,
        caseFirst: Union[Literal["lower", "upper"], DefaultType] = DEFAULT,
        caseLevel: Union[bool, DefaultType] = DEFAULT,
        country: Union[str, DefaultType] = DEFAULT,
        decomposition: Union[Literal["no", "identical"], DefaultType] = DEFAULT,
        hiraganaQuaternaryMode: Union[bool, DefaultType] = DEFAULT,
        language: Union[str, DefaultType] = DEFAULT,
        numeric: Union[bool, DefaultType] = DEFAULT,
        rules: Union[str, DefaultType] = DEFAULT,
        strength: Union[
            Literal["primary", "secondary", "tertiary", "quaternary", "identical"],
            DefaultType,
        ] = DEFAULT,
        variableTop: Union[str, DefaultType] = DEFAULT,
        variant: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if alternate is not DEFAULT:
            kwargs["alternate"] = alternate
        if caseFirst is not DEFAULT:
            kwargs["caseFirst"] = caseFirst
        if caseLevel is not DEFAULT:
            kwargs["caseLevel"] = caseLevel
        if country is not DEFAULT:
            kwargs["country"] = country
        if decomposition is not DEFAULT:
            kwargs["decomposition"] = decomposition
        if hiraganaQuaternaryMode is not DEFAULT:
            kwargs["hiraganaQuaternaryMode"] = hiraganaQuaternaryMode
        if language is not DEFAULT:
            kwargs["language"] = language
        if numeric is not DEFAULT:
            kwargs["numeric"] = numeric
        if rules is not DEFAULT:
            kwargs["rules"] = rules
        if strength is not DEFAULT:
            kwargs["strength"] = strength
        if variableTop is not DEFAULT:
            kwargs["variableTop"] = variableTop
        if variant is not DEFAULT:
            kwargs["variant"] = variant
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuFoldingTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg unicode_set_filter: (required)
    :arg version:
    """

    type: Any
    unicode_set_filter: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        unicode_set_filter: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if unicode_set_filter is not DEFAULT:
            kwargs["unicode_set_filter"] = unicode_set_filter
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuNormalizationCharFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg mode:
    :arg name:
    :arg unicode_set_filter:
    :arg version:
    """

    type: Any
    mode: Union[Literal["decompose", "compose"], DefaultType]
    name: Union[Literal["nfc", "nfkc", "nfkc_cf"], DefaultType]
    unicode_set_filter: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        mode: Union[Literal["decompose", "compose"], DefaultType] = DEFAULT,
        name: Union[Literal["nfc", "nfkc", "nfkc_cf"], DefaultType] = DEFAULT,
        unicode_set_filter: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if name is not DEFAULT:
            kwargs["name"] = name
        if unicode_set_filter is not DEFAULT:
            kwargs["unicode_set_filter"] = unicode_set_filter
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg name: (required)
    :arg version:
    """

    type: Any
    name: Union[Literal["nfc", "nfkc", "nfkc_cf"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        name: Union[Literal["nfc", "nfkc", "nfkc_cf"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if name is not DEFAULT:
            kwargs["name"] = name
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg rule_files: (required)
    :arg version:
    """

    type: Any
    rule_files: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        rule_files: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if rule_files is not DEFAULT:
            kwargs["rule_files"] = rule_files
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IcuTransformTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg id: (required)
    :arg dir:
    :arg version:
    """

    type: Any
    id: Union[str, DefaultType]
    dir: Union[Literal["forward", "reverse"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        id: Union[str, DefaultType] = DEFAULT,
        dir: Union[Literal["forward", "reverse"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if id is not DEFAULT:
            kwargs["id"] = id
        if dir is not DEFAULT:
            kwargs["dir"] = dir
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IndicNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class InferenceConfigContainer(AttrDict[Any]):
    """
    :arg regression: Regression configuration for inference.
    :arg classification: Classification configuration for inference.
    """

    regression: Union["RegressionInferenceOptions", Dict[str, Any], DefaultType]
    classification: Union["ClassificationInferenceOptions", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        regression: Union[
            "RegressionInferenceOptions", Dict[str, Any], DefaultType
        ] = DEFAULT,
        classification: Union[
            "ClassificationInferenceOptions", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if regression is not DEFAULT:
            kwargs["regression"] = regression
        if classification is not DEFAULT:
            kwargs["classification"] = classification
        super().__init__(kwargs)


class InferenceString(AttrDict[Any]):
    """
    :arg type: (required) The type of data that the value represents.
    :arg value: (required) String which may be raw text, the string
        representation of some other data such as an image in base64, or a
        URL that points to the data.
    :arg format: The format of the data. If null, the default data format
        for the given type is used.
    """

    type: Union[Literal["text", "image", "audio", "video", "pdf"], DefaultType]
    value: Union[str, DefaultType]
    format: Union[Literal["text", "base64", "url"], None, DefaultType]

    def __init__(
        self,
        *,
        type: Union[
            Literal["text", "image", "audio", "video", "pdf"], DefaultType
        ] = DEFAULT,
        value: Union[str, DefaultType] = DEFAULT,
        format: Union[Literal["text", "base64", "url"], None, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if value is not DEFAULT:
            kwargs["value"] = value
        if format is not DEFAULT:
            kwargs["format"] = format
        super().__init__(kwargs)


class InnerHits(AttrDict[Any]):
    """
    :arg name: The name for the particular inner hit definition in the
        response. Useful when a search request contains multiple inner
        hits.
    :arg size: The maximum number of hits to return per `inner_hits`.
        Defaults to `3` if omitted.
    :arg from: Inner hit starting document offset.
    :arg collapse:
    :arg docvalue_fields:
    :arg explain:
    :arg highlight:
    :arg ignore_unmapped:
    :arg script_fields:
    :arg seq_no_primary_term:
    :arg field:
    :arg fields:
    :arg sort: How the inner hits should be sorted per `inner_hits`. By
        default, inner hits are sorted by score.
    :arg _source:
    :arg stored_fields:
    :arg track_scores:
    :arg version:
    """

    name: Union[str, DefaultType]
    size: Union[int, DefaultType]
    from_: Union[int, DefaultType]
    collapse: Union["FieldCollapse", Dict[str, Any], DefaultType]
    docvalue_fields: Union[
        Sequence["FieldAndFormat"], Sequence[Dict[str, Any]], DefaultType
    ]
    explain: Union[bool, DefaultType]
    highlight: Union["Highlight", Dict[str, Any], DefaultType]
    ignore_unmapped: Union[bool, DefaultType]
    script_fields: Union[
        Mapping[Union[str, InstrumentedField], "ScriptField"],
        Dict[str, Any],
        DefaultType,
    ]
    seq_no_primary_term: Union[bool, DefaultType]
    field: Union[Sequence[Union[str, InstrumentedField]], DefaultType]
    fields: Union[Sequence["FieldAndFormat"], Sequence[Dict[str, Any]], DefaultType]
    sort: Union[
        Union[Union[str, InstrumentedField], "SortOptions"],
        Sequence[Union[Union[str, InstrumentedField], "SortOptions"]],
        Dict[str, Any],
        DefaultType,
    ]
    _source: Union[bool, "SourceFilter", Dict[str, Any], DefaultType]
    stored_fields: Union[
        Union[str, InstrumentedField],
        Sequence[Union[str, InstrumentedField]],
        DefaultType,
    ]
    track_scores: Union[bool, DefaultType]
    version: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        name: Union[str, DefaultType] = DEFAULT,
        size: Union[int, DefaultType] = DEFAULT,
        from_: Union[int, DefaultType] = DEFAULT,
        collapse: Union["FieldCollapse", Dict[str, Any], DefaultType] = DEFAULT,
        docvalue_fields: Union[
            Sequence["FieldAndFormat"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        explain: Union[bool, DefaultType] = DEFAULT,
        highlight: Union["Highlight", Dict[str, Any], DefaultType] = DEFAULT,
        ignore_unmapped: Union[bool, DefaultType] = DEFAULT,
        script_fields: Union[
            Mapping[Union[str, InstrumentedField], "ScriptField"],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        seq_no_primary_term: Union[bool, DefaultType] = DEFAULT,
        field: Union[Sequence[Union[str, InstrumentedField]], DefaultType] = DEFAULT,
        fields: Union[
            Sequence["FieldAndFormat"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        sort: Union[
            Union[Union[str, InstrumentedField], "SortOptions"],
            Sequence[Union[Union[str, InstrumentedField], "SortOptions"]],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        _source: Union[bool, "SourceFilter", Dict[str, Any], DefaultType] = DEFAULT,
        stored_fields: Union[
            Union[str, InstrumentedField],
            Sequence[Union[str, InstrumentedField]],
            DefaultType,
        ] = DEFAULT,
        track_scores: Union[bool, DefaultType] = DEFAULT,
        version: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if name is not DEFAULT:
            kwargs["name"] = name
        if size is not DEFAULT:
            kwargs["size"] = size
        if from_ is not DEFAULT:
            kwargs["from_"] = from_
        if collapse is not DEFAULT:
            kwargs["collapse"] = collapse
        if docvalue_fields is not DEFAULT:
            kwargs["docvalue_fields"] = docvalue_fields
        if explain is not DEFAULT:
            kwargs["explain"] = explain
        if highlight is not DEFAULT:
            kwargs["highlight"] = highlight
        if ignore_unmapped is not DEFAULT:
            kwargs["ignore_unmapped"] = ignore_unmapped
        if script_fields is not DEFAULT:
            kwargs["script_fields"] = str(script_fields)
        if seq_no_primary_term is not DEFAULT:
            kwargs["seq_no_primary_term"] = seq_no_primary_term
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if fields is not DEFAULT:
            kwargs["fields"] = fields
        if sort is not DEFAULT:
            kwargs["sort"] = str(sort)
        if _source is not DEFAULT:
            kwargs["_source"] = _source
        if stored_fields is not DEFAULT:
            kwargs["stored_fields"] = str(stored_fields)
        if track_scores is not DEFAULT:
            kwargs["track_scores"] = track_scores
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class IntervalsAllOf(AttrDict[Any]):
    """
    :arg intervals: (required) An array of rules to combine. All rules
        must produce a match in a document for the overall source to
        match.
    :arg max_gaps: Maximum number of positions between the matching terms.
        Intervals produced by the rules further apart than this are not
        considered matches. Defaults to `-1` if omitted.
    :arg ordered: If `true`, intervals produced by the rules should appear
        in the order in which they are specified.
    :arg filter: Rule used to filter returned intervals.
    """

    intervals: Union[
        Sequence["IntervalsContainer"], Sequence[Dict[str, Any]], DefaultType
    ]
    max_gaps: Union[int, DefaultType]
    ordered: Union[bool, DefaultType]
    filter: Union["IntervalsFilter", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        intervals: Union[
            Sequence["IntervalsContainer"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        max_gaps: Union[int, DefaultType] = DEFAULT,
        ordered: Union[bool, DefaultType] = DEFAULT,
        filter: Union["IntervalsFilter", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if intervals is not DEFAULT:
            kwargs["intervals"] = intervals
        if max_gaps is not DEFAULT:
            kwargs["max_gaps"] = max_gaps
        if ordered is not DEFAULT:
            kwargs["ordered"] = ordered
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        super().__init__(kwargs)


class IntervalsAnyOf(AttrDict[Any]):
    """
    :arg intervals: (required) An array of rules to match.
    :arg filter: Rule used to filter returned intervals.
    """

    intervals: Union[
        Sequence["IntervalsContainer"], Sequence[Dict[str, Any]], DefaultType
    ]
    filter: Union["IntervalsFilter", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        intervals: Union[
            Sequence["IntervalsContainer"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        filter: Union["IntervalsFilter", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if intervals is not DEFAULT:
            kwargs["intervals"] = intervals
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        super().__init__(kwargs)


class IntervalsContainer(AttrDict[Any]):
    """
    :arg all_of: Returns matches that span a combination of other rules.
    :arg any_of: Returns intervals produced by any of its sub-rules.
    :arg fuzzy: Matches analyzed text.
    :arg match: Matches analyzed text.
    :arg prefix: Matches terms that start with a specified set of
        characters.
    :arg range:
    :arg regexp:
    :arg wildcard: Matches terms using a wildcard pattern.
    """

    all_of: Union["IntervalsAllOf", Dict[str, Any], DefaultType]
    any_of: Union["IntervalsAnyOf", Dict[str, Any], DefaultType]
    fuzzy: Union["IntervalsFuzzy", Dict[str, Any], DefaultType]
    match: Union["IntervalsMatch", Dict[str, Any], DefaultType]
    prefix: Union["IntervalsPrefix", Dict[str, Any], DefaultType]
    range: Union["IntervalsRange", Dict[str, Any], DefaultType]
    regexp: Union["IntervalsRegexp", Dict[str, Any], DefaultType]
    wildcard: Union["IntervalsWildcard", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        all_of: Union["IntervalsAllOf", Dict[str, Any], DefaultType] = DEFAULT,
        any_of: Union["IntervalsAnyOf", Dict[str, Any], DefaultType] = DEFAULT,
        fuzzy: Union["IntervalsFuzzy", Dict[str, Any], DefaultType] = DEFAULT,
        match: Union["IntervalsMatch", Dict[str, Any], DefaultType] = DEFAULT,
        prefix: Union["IntervalsPrefix", Dict[str, Any], DefaultType] = DEFAULT,
        range: Union["IntervalsRange", Dict[str, Any], DefaultType] = DEFAULT,
        regexp: Union["IntervalsRegexp", Dict[str, Any], DefaultType] = DEFAULT,
        wildcard: Union["IntervalsWildcard", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if all_of is not DEFAULT:
            kwargs["all_of"] = all_of
        if any_of is not DEFAULT:
            kwargs["any_of"] = any_of
        if fuzzy is not DEFAULT:
            kwargs["fuzzy"] = fuzzy
        if match is not DEFAULT:
            kwargs["match"] = match
        if prefix is not DEFAULT:
            kwargs["prefix"] = prefix
        if range is not DEFAULT:
            kwargs["range"] = range
        if regexp is not DEFAULT:
            kwargs["regexp"] = regexp
        if wildcard is not DEFAULT:
            kwargs["wildcard"] = wildcard
        super().__init__(kwargs)


class IntervalsFilter(AttrDict[Any]):
    """
    :arg after: Query used to return intervals that follow an interval
        from the `filter` rule.
    :arg before: Query used to return intervals that occur before an
        interval from the `filter` rule.
    :arg contained_by: Query used to return intervals contained by an
        interval from the `filter` rule.
    :arg containing: Query used to return intervals that contain an
        interval from the `filter` rule.
    :arg not_contained_by: Query used to return intervals that are **not**
        contained by an interval from the `filter` rule.
    :arg not_containing: Query used to return intervals that do **not**
        contain an interval from the `filter` rule.
    :arg not_overlapping: Query used to return intervals that do **not**
        overlap with an interval from the `filter` rule.
    :arg overlapping: Query used to return intervals that overlap with an
        interval from the `filter` rule.
    :arg script: Script used to return matching documents. This script
        must return a boolean value: `true` or `false`.
    """

    after: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    before: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    contained_by: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    containing: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    not_contained_by: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    not_containing: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    not_overlapping: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    overlapping: Union["IntervalsContainer", Dict[str, Any], DefaultType]
    script: Union["Script", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        after: Union["IntervalsContainer", Dict[str, Any], DefaultType] = DEFAULT,
        before: Union["IntervalsContainer", Dict[str, Any], DefaultType] = DEFAULT,
        contained_by: Union[
            "IntervalsContainer", Dict[str, Any], DefaultType
        ] = DEFAULT,
        containing: Union["IntervalsContainer", Dict[str, Any], DefaultType] = DEFAULT,
        not_contained_by: Union[
            "IntervalsContainer", Dict[str, Any], DefaultType
        ] = DEFAULT,
        not_containing: Union[
            "IntervalsContainer", Dict[str, Any], DefaultType
        ] = DEFAULT,
        not_overlapping: Union[
            "IntervalsContainer", Dict[str, Any], DefaultType
        ] = DEFAULT,
        overlapping: Union["IntervalsContainer", Dict[str, Any], DefaultType] = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if after is not DEFAULT:
            kwargs["after"] = after
        if before is not DEFAULT:
            kwargs["before"] = before
        if contained_by is not DEFAULT:
            kwargs["contained_by"] = contained_by
        if containing is not DEFAULT:
            kwargs["containing"] = containing
        if not_contained_by is not DEFAULT:
            kwargs["not_contained_by"] = not_contained_by
        if not_containing is not DEFAULT:
            kwargs["not_containing"] = not_containing
        if not_overlapping is not DEFAULT:
            kwargs["not_overlapping"] = not_overlapping
        if overlapping is not DEFAULT:
            kwargs["overlapping"] = overlapping
        if script is not DEFAULT:
            kwargs["script"] = script
        super().__init__(kwargs)


class IntervalsFuzzy(AttrDict[Any]):
    """
    :arg term: (required) The term to match.
    :arg analyzer: Analyzer used to normalize the term.
    :arg fuzziness: Maximum edit distance allowed for matching. Defaults
        to `auto` if omitted.
    :arg prefix_length: Number of beginning characters left unchanged when
        creating expansions.
    :arg transpositions: Indicates whether edits include transpositions of
        two adjacent characters (for example, `ab` to `ba`). Defaults to
        `True` if omitted.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `term` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    """

    term: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    fuzziness: Union[str, int, DefaultType]
    prefix_length: Union[int, DefaultType]
    transpositions: Union[bool, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        term: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        fuzziness: Union[str, int, DefaultType] = DEFAULT,
        prefix_length: Union[int, DefaultType] = DEFAULT,
        transpositions: Union[bool, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if term is not DEFAULT:
            kwargs["term"] = term
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if fuzziness is not DEFAULT:
            kwargs["fuzziness"] = fuzziness
        if prefix_length is not DEFAULT:
            kwargs["prefix_length"] = prefix_length
        if transpositions is not DEFAULT:
            kwargs["transpositions"] = transpositions
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        super().__init__(kwargs)


class IntervalsMatch(AttrDict[Any]):
    """
    :arg query: (required) Text you wish to find in the provided field.
    :arg analyzer: Analyzer used to analyze terms in the query.
    :arg max_gaps: Maximum number of positions between the matching terms.
        Terms further apart than this are not considered matches. Defaults
        to `-1` if omitted.
    :arg ordered: If `true`, matching terms must appear in their specified
        order.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `term` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    :arg filter: An optional interval filter.
    """

    query: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    max_gaps: Union[int, DefaultType]
    ordered: Union[bool, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]
    filter: Union["IntervalsFilter", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        max_gaps: Union[int, DefaultType] = DEFAULT,
        ordered: Union[bool, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        filter: Union["IntervalsFilter", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if max_gaps is not DEFAULT:
            kwargs["max_gaps"] = max_gaps
        if ordered is not DEFAULT:
            kwargs["ordered"] = ordered
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        super().__init__(kwargs)


class IntervalsPrefix(AttrDict[Any]):
    """
    :arg prefix: (required) Beginning characters of terms you wish to find
        in the top-level field.
    :arg analyzer: Analyzer used to analyze the `prefix`.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `prefix` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    """

    prefix: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        prefix: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if prefix is not DEFAULT:
            kwargs["prefix"] = prefix
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        super().__init__(kwargs)


class IntervalsQuery(AttrDict[Any]):
    """
    :arg all_of: Returns matches that span a combination of other rules.
    :arg any_of: Returns intervals produced by any of its sub-rules.
    :arg fuzzy: Matches terms that are similar to the provided term,
        within an edit distance defined by `fuzziness`.
    :arg match: Matches analyzed text.
    :arg prefix: Matches terms that start with a specified set of
        characters.
    :arg range:
    :arg regexp:
    :arg wildcard: Matches terms using a wildcard pattern.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    all_of: Union["IntervalsAllOf", Dict[str, Any], DefaultType]
    any_of: Union["IntervalsAnyOf", Dict[str, Any], DefaultType]
    fuzzy: Union["IntervalsFuzzy", Dict[str, Any], DefaultType]
    match: Union["IntervalsMatch", Dict[str, Any], DefaultType]
    prefix: Union["IntervalsPrefix", Dict[str, Any], DefaultType]
    range: Union["IntervalsRange", Dict[str, Any], DefaultType]
    regexp: Union["IntervalsRegexp", Dict[str, Any], DefaultType]
    wildcard: Union["IntervalsWildcard", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        all_of: Union["IntervalsAllOf", Dict[str, Any], DefaultType] = DEFAULT,
        any_of: Union["IntervalsAnyOf", Dict[str, Any], DefaultType] = DEFAULT,
        fuzzy: Union["IntervalsFuzzy", Dict[str, Any], DefaultType] = DEFAULT,
        match: Union["IntervalsMatch", Dict[str, Any], DefaultType] = DEFAULT,
        prefix: Union["IntervalsPrefix", Dict[str, Any], DefaultType] = DEFAULT,
        range: Union["IntervalsRange", Dict[str, Any], DefaultType] = DEFAULT,
        regexp: Union["IntervalsRegexp", Dict[str, Any], DefaultType] = DEFAULT,
        wildcard: Union["IntervalsWildcard", Dict[str, Any], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if all_of is not DEFAULT:
            kwargs["all_of"] = all_of
        if any_of is not DEFAULT:
            kwargs["any_of"] = any_of
        if fuzzy is not DEFAULT:
            kwargs["fuzzy"] = fuzzy
        if match is not DEFAULT:
            kwargs["match"] = match
        if prefix is not DEFAULT:
            kwargs["prefix"] = prefix
        if range is not DEFAULT:
            kwargs["range"] = range
        if regexp is not DEFAULT:
            kwargs["regexp"] = regexp
        if wildcard is not DEFAULT:
            kwargs["wildcard"] = wildcard
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class IntervalsRange(AttrDict[Any]):
    """
    :arg analyzer: Analyzer used to analyze the `prefix`.
    :arg gte: Lower term, either gte or gt must be provided.
    :arg gt: Lower term, either gte or gt must be provided.
    :arg lte: Upper term, either lte or lt must be provided.
    :arg lt: Upper term, either lte or lt must be provided.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `prefix` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    """

    analyzer: Union[str, DefaultType]
    gte: Union[str, DefaultType]
    gt: Union[str, DefaultType]
    lte: Union[str, DefaultType]
    lt: Union[str, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        analyzer: Union[str, DefaultType] = DEFAULT,
        gte: Union[str, DefaultType] = DEFAULT,
        gt: Union[str, DefaultType] = DEFAULT,
        lte: Union[str, DefaultType] = DEFAULT,
        lt: Union[str, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if gte is not DEFAULT:
            kwargs["gte"] = gte
        if gt is not DEFAULT:
            kwargs["gt"] = gt
        if lte is not DEFAULT:
            kwargs["lte"] = lte
        if lt is not DEFAULT:
            kwargs["lt"] = lt
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        super().__init__(kwargs)


class IntervalsRegexp(AttrDict[Any]):
    """
    :arg pattern: (required) Regex pattern.
    :arg analyzer: Analyzer used to analyze the `prefix`.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `prefix` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    """

    pattern: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        pattern: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        super().__init__(kwargs)


class IntervalsWildcard(AttrDict[Any]):
    """
    :arg pattern: (required) Wildcard pattern used to find matching terms.
    :arg analyzer: Analyzer used to analyze the `pattern`. Defaults to the
        top-level field's analyzer.
    :arg use_field: If specified, match intervals from this field rather
        than the top-level field. The `pattern` is normalized using the
        search analyzer from this field, unless `analyzer` is specified
        separately.
    """

    pattern: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    use_field: Union[str, InstrumentedField, DefaultType]

    def __init__(
        self,
        *,
        pattern: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        use_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if use_field is not DEFAULT:
            kwargs["use_field"] = str(use_field)
        super().__init__(kwargs)


class IpRangeAggregationRange(AttrDict[Any]):
    """
    :arg from: Start of the range.
    :arg mask: IP range defined as a CIDR mask.
    :arg to: End of the range.
    """

    from_: Union[str, None, DefaultType]
    mask: Union[str, DefaultType]
    to: Union[str, None, DefaultType]

    def __init__(
        self,
        *,
        from_: Union[str, None, DefaultType] = DEFAULT,
        mask: Union[str, DefaultType] = DEFAULT,
        to: Union[str, None, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if from_ is not DEFAULT:
            kwargs["from_"] = from_
        if mask is not DEFAULT:
            kwargs["mask"] = mask
        if to is not DEFAULT:
            kwargs["to"] = to
        super().__init__(kwargs)


class JaStopTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg stopwords:
    :arg version:
    """

    type: Any
    stopwords: Union[
        Literal[
            "_arabic_",
            "_armenian_",
            "_basque_",
            "_bengali_",
            "_brazilian_",
            "_bulgarian_",
            "_catalan_",
            "_czech_",
            "_danish_",
            "_dutch_",
            "_english_",
            "_estonian_",
            "_finnish_",
            "_french_",
            "_galician_",
            "_german_",
            "_greek_",
            "_hindi_",
            "_hungarian_",
            "_indonesian_",
            "_irish_",
            "_italian_",
            "_latvian_",
            "_lithuanian_",
            "_norwegian_",
            "_persian_",
            "_portuguese_",
            "_romanian_",
            "_russian_",
            "_serbian_",
            "_sorani_",
            "_spanish_",
            "_swedish_",
            "_thai_",
            "_turkish_",
            "_none_",
        ],
        Sequence[str],
        DefaultType,
    ]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        stopwords: Union[
            Literal[
                "_arabic_",
                "_armenian_",
                "_basque_",
                "_bengali_",
                "_brazilian_",
                "_bulgarian_",
                "_catalan_",
                "_czech_",
                "_danish_",
                "_dutch_",
                "_english_",
                "_estonian_",
                "_finnish_",
                "_french_",
                "_galician_",
                "_german_",
                "_greek_",
                "_hindi_",
                "_hungarian_",
                "_indonesian_",
                "_irish_",
                "_italian_",
                "_latvian_",
                "_lithuanian_",
                "_norwegian_",
                "_persian_",
                "_portuguese_",
                "_romanian_",
                "_russian_",
                "_serbian_",
                "_sorani_",
                "_spanish_",
                "_swedish_",
                "_thai_",
                "_turkish_",
                "_none_",
            ],
            Sequence[str],
            DefaultType,
        ] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if stopwords is not DEFAULT:
            kwargs["stopwords"] = stopwords
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KeepTypesTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg types: (required) List of token types to keep or remove.
    :arg mode: Indicates whether to keep or remove the specified token
        types.
    :arg version:
    """

    type: Any
    types: Union[Sequence[str], DefaultType]
    mode: Union[Literal["include", "exclude"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        types: Union[Sequence[str], DefaultType] = DEFAULT,
        mode: Union[Literal["include", "exclude"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if types is not DEFAULT:
            kwargs["types"] = types
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KeepWordsTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg keep_words: List of words to keep. Only tokens that match words
        in this list are included in the output. Either this parameter or
        `keep_words_path` must be specified.
    :arg keep_words_case: If `true`, lowercase all keep words. Defaults to
        `false`.
    :arg keep_words_path: Path to a file that contains a list of words to
        keep. Only tokens that match words in this list are included in
        the output. This path must be absolute or relative to the `config`
        location, and the file must be UTF-8 encoded. Each word in the
        file must be separated by a line break. Either this parameter or
        `keep_words` must be specified.
    :arg version:
    """

    type: Any
    keep_words: Union[Sequence[str], DefaultType]
    keep_words_case: Union[bool, DefaultType]
    keep_words_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        keep_words: Union[Sequence[str], DefaultType] = DEFAULT,
        keep_words_case: Union[bool, DefaultType] = DEFAULT,
        keep_words_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if keep_words is not DEFAULT:
            kwargs["keep_words"] = keep_words
        if keep_words_case is not DEFAULT:
            kwargs["keep_words_case"] = keep_words_case
        if keep_words_path is not DEFAULT:
            kwargs["keep_words_path"] = keep_words_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KeywordMarkerTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg ignore_case: If `true`, matching for the `keywords` and
        `keywords_path` parameters ignores letter case. Defaults to
        `false`.
    :arg keywords: Array of keywords. Tokens that match these keywords are
        not stemmed. This parameter, `keywords_path`, or
        `keywords_pattern` must be specified. You cannot specify this
        parameter and `keywords_pattern`.
    :arg keywords_path: Path to a file that contains a list of keywords.
        Tokens that match these keywords are not stemmed. This path must
        be absolute or relative to the `config` location, and the file
        must be UTF-8 encoded. Each word in the file must be separated by
        a line break. This parameter, `keywords`, or `keywords_pattern`
        must be specified. You cannot specify this parameter and
        `keywords_pattern`.
    :arg keywords_pattern: Java regular expression used to match tokens.
        Tokens that match this expression are marked as keywords and not
        stemmed. This parameter, `keywords`, or `keywords_path` must be
        specified. You cannot specify this parameter and `keywords` or
        `keywords_pattern`.
    :arg version:
    """

    type: Any
    ignore_case: Union[bool, DefaultType]
    keywords: Union[str, Sequence[str], DefaultType]
    keywords_path: Union[str, DefaultType]
    keywords_pattern: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        ignore_case: Union[bool, DefaultType] = DEFAULT,
        keywords: Union[str, Sequence[str], DefaultType] = DEFAULT,
        keywords_path: Union[str, DefaultType] = DEFAULT,
        keywords_pattern: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if ignore_case is not DEFAULT:
            kwargs["ignore_case"] = ignore_case
        if keywords is not DEFAULT:
            kwargs["keywords"] = keywords
        if keywords_path is not DEFAULT:
            kwargs["keywords_path"] = keywords_path
        if keywords_pattern is not DEFAULT:
            kwargs["keywords_pattern"] = keywords_pattern
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KeywordRepeatTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KeywordTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg buffer_size:  Defaults to `256` if omitted.
    :arg version:
    """

    type: Any
    buffer_size: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        buffer_size: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if buffer_size is not DEFAULT:
            kwargs["buffer_size"] = buffer_size
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KuromojiIterationMarkCharFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg normalize_kana: (required)
    :arg normalize_kanji: (required)
    :arg version:
    """

    type: Any
    normalize_kana: Union[bool, DefaultType]
    normalize_kanji: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        normalize_kana: Union[bool, DefaultType] = DEFAULT,
        normalize_kanji: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if normalize_kana is not DEFAULT:
            kwargs["normalize_kana"] = normalize_kana
        if normalize_kanji is not DEFAULT:
            kwargs["normalize_kanji"] = normalize_kanji
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KuromojiPartOfSpeechTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg stoptags: (required)
    :arg version:
    """

    type: Any
    stoptags: Union[Sequence[str], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        stoptags: Union[Sequence[str], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if stoptags is not DEFAULT:
            kwargs["stoptags"] = stoptags
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KuromojiReadingFormTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg use_romaji: (required)
    :arg version:
    """

    type: Any
    use_romaji: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        use_romaji: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if use_romaji is not DEFAULT:
            kwargs["use_romaji"] = use_romaji
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KuromojiStemmerTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg minimum_length: (required)
    :arg version:
    """

    type: Any
    minimum_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        minimum_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if minimum_length is not DEFAULT:
            kwargs["minimum_length"] = minimum_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class KuromojiTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg mode: (required)
    :arg discard_punctuation:
    :arg nbest_cost:
    :arg nbest_examples:
    :arg user_dictionary:
    :arg user_dictionary_rules:
    :arg discard_compound_token:
    :arg lenient: If `true`, duplicate entries in the user dictionary are
        removed. If `false`, duplicates cause an error.
    :arg version:
    """

    type: Any
    mode: Union[Literal["normal", "search", "extended"], DefaultType]
    discard_punctuation: Union[bool, DefaultType]
    nbest_cost: Union[int, DefaultType]
    nbest_examples: Union[str, DefaultType]
    user_dictionary: Union[str, DefaultType]
    user_dictionary_rules: Union[Sequence[str], DefaultType]
    discard_compound_token: Union[bool, DefaultType]
    lenient: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        mode: Union[Literal["normal", "search", "extended"], DefaultType] = DEFAULT,
        discard_punctuation: Union[bool, DefaultType] = DEFAULT,
        nbest_cost: Union[int, DefaultType] = DEFAULT,
        nbest_examples: Union[str, DefaultType] = DEFAULT,
        user_dictionary: Union[str, DefaultType] = DEFAULT,
        user_dictionary_rules: Union[Sequence[str], DefaultType] = DEFAULT,
        discard_compound_token: Union[bool, DefaultType] = DEFAULT,
        lenient: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if discard_punctuation is not DEFAULT:
            kwargs["discard_punctuation"] = discard_punctuation
        if nbest_cost is not DEFAULT:
            kwargs["nbest_cost"] = nbest_cost
        if nbest_examples is not DEFAULT:
            kwargs["nbest_examples"] = nbest_examples
        if user_dictionary is not DEFAULT:
            kwargs["user_dictionary"] = user_dictionary
        if user_dictionary_rules is not DEFAULT:
            kwargs["user_dictionary_rules"] = user_dictionary_rules
        if discard_compound_token is not DEFAULT:
            kwargs["discard_compound_token"] = discard_compound_token
        if lenient is not DEFAULT:
            kwargs["lenient"] = lenient
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class LatLonGeoLocation(AttrDict[Any]):
    """
    :arg lat: (required) Latitude
    :arg lon: (required) Longitude
    """

    lat: Union[float, DefaultType]
    lon: Union[float, DefaultType]

    def __init__(
        self,
        *,
        lat: Union[float, DefaultType] = DEFAULT,
        lon: Union[float, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if lat is not DEFAULT:
            kwargs["lat"] = lat
        if lon is not DEFAULT:
            kwargs["lon"] = lon
        super().__init__(kwargs)


class LengthTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max: Maximum character length of a token. Longer tokens are
        excluded from the output. Defaults to `Integer.MAX_VALUE`, which
        is `2^31-1` or `2147483647`.
    :arg min: Minimum character length of a token. Shorter tokens are
        excluded from the output. Defaults to `0`.
    :arg version:
    """

    type: Any
    max: Union[int, DefaultType]
    min: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max: Union[int, DefaultType] = DEFAULT,
        min: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max is not DEFAULT:
            kwargs["max"] = max
        if min is not DEFAULT:
            kwargs["min"] = min
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class LetterTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class LikeDocument(AttrDict[Any]):
    """
    :arg doc: A document not present in the index.
    :arg fields:
    :arg _id: ID of a document.
    :arg _index: Index of a document.
    :arg per_field_analyzer: Overrides the default analyzer.
    :arg routing:
    :arg version:
    :arg version_type:  Defaults to `internal` if omitted.
    """

    doc: Any
    fields: Union[Sequence[Union[str, InstrumentedField]], DefaultType]
    _id: Union[str, DefaultType]
    _index: Union[str, DefaultType]
    per_field_analyzer: Union[Mapping[Union[str, InstrumentedField], str], DefaultType]
    routing: Union[str, DefaultType]
    version: Union[int, DefaultType]
    version_type: Union[Literal["internal", "external", "external_gte"], DefaultType]

    def __init__(
        self,
        *,
        doc: Any = DEFAULT,
        fields: Union[Sequence[Union[str, InstrumentedField]], DefaultType] = DEFAULT,
        _id: Union[str, DefaultType] = DEFAULT,
        _index: Union[str, DefaultType] = DEFAULT,
        per_field_analyzer: Union[
            Mapping[Union[str, InstrumentedField], str], DefaultType
        ] = DEFAULT,
        routing: Union[str, DefaultType] = DEFAULT,
        version: Union[int, DefaultType] = DEFAULT,
        version_type: Union[
            Literal["internal", "external", "external_gte"], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if doc is not DEFAULT:
            kwargs["doc"] = doc
        if fields is not DEFAULT:
            kwargs["fields"] = str(fields)
        if _id is not DEFAULT:
            kwargs["_id"] = _id
        if _index is not DEFAULT:
            kwargs["_index"] = _index
        if per_field_analyzer is not DEFAULT:
            kwargs["per_field_analyzer"] = str(per_field_analyzer)
        if routing is not DEFAULT:
            kwargs["routing"] = routing
        if version is not DEFAULT:
            kwargs["version"] = version
        if version_type is not DEFAULT:
            kwargs["version_type"] = version_type
        super().__init__(kwargs)


class LimitTokenCountTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg consume_all_tokens: If `true`, the limit filter exhausts the
        token stream, even if the `max_token_count` has already been
        reached. Defaults to `false`.
    :arg max_token_count: Maximum number of tokens to keep. Once this
        limit is reached, any remaining tokens are excluded from the
        output. Defaults to `1`.
    :arg version:
    """

    type: Any
    consume_all_tokens: Union[bool, DefaultType]
    max_token_count: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        consume_all_tokens: Union[bool, DefaultType] = DEFAULT,
        max_token_count: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if consume_all_tokens is not DEFAULT:
            kwargs["consume_all_tokens"] = consume_all_tokens
        if max_token_count is not DEFAULT:
            kwargs["max_token_count"] = max_token_count
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class LookupQueryVectorBuilder(AttrDict[Any]):
    """
    :arg id: (required) The ID of the document to fetch the vector from
    :arg index: (required) The name of the index to fetch the document
        from
    :arg path: (required) The name of the field containing the vector
    :arg routing: The routing value to use when fetching the document
    """

    id: Union[str, DefaultType]
    index: Union[str, DefaultType]
    path: Union[str, DefaultType]
    routing: Union[str, DefaultType]

    def __init__(
        self,
        *,
        id: Union[str, DefaultType] = DEFAULT,
        index: Union[str, DefaultType] = DEFAULT,
        path: Union[str, DefaultType] = DEFAULT,
        routing: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if id is not DEFAULT:
            kwargs["id"] = id
        if index is not DEFAULT:
            kwargs["index"] = index
        if path is not DEFAULT:
            kwargs["path"] = path
        if routing is not DEFAULT:
            kwargs["routing"] = routing
        super().__init__(kwargs)


class LowercaseTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg language: Language-specific lowercase token filter to use.
    :arg version:
    """

    type: Any
    language: Union[Literal["greek", "irish", "turkish"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        language: Union[Literal["greek", "irish", "turkish"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if language is not DEFAULT:
            kwargs["language"] = language
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class LowercaseTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class MappingCharFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg mappings:
    :arg mappings_path:
    :arg version:
    """

    type: Any
    mappings: Union[Sequence[str], DefaultType]
    mappings_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        mappings: Union[Sequence[str], DefaultType] = DEFAULT,
        mappings_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if mappings is not DEFAULT:
            kwargs["mappings"] = mappings
        if mappings_path is not DEFAULT:
            kwargs["mappings_path"] = mappings_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class MatchBoolPrefixQuery(AttrDict[Any]):
    """
    :arg query: (required) Terms you wish to find in the provided field.
        The last term is used in a prefix query.
    :arg analyzer: Analyzer used to convert the text in the query value
        into tokens.
    :arg fuzziness: Maximum edit distance allowed for matching. Can be
        applied to the term subqueries constructed for all terms but the
        final term.
    :arg fuzzy_rewrite: Method used to rewrite the query. Can be applied
        to the term subqueries constructed for all terms but the final
        term.
    :arg fuzzy_transpositions: If `true`, edits for fuzzy matching include
        transpositions of two adjacent characters (for example, `ab` to
        `ba`). Can be applied to the term subqueries constructed for all
        terms but the final term. Defaults to `True` if omitted.
    :arg max_expansions: Maximum number of terms to which the query will
        expand. Can be applied to the term subqueries constructed for all
        terms but the final term. Defaults to `50` if omitted.
    :arg minimum_should_match: Minimum number of clauses that must match
        for a document to be returned. Applied to the constructed bool
        query.
    :arg operator: Boolean logic used to interpret text in the query
        value. Applied to the constructed bool query. Defaults to `or` if
        omitted.
    :arg prefix_length: Number of beginning characters left unchanged for
        fuzzy matching. Can be applied to the term subqueries constructed
        for all terms but the final term.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    query: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    fuzziness: Union[str, int, DefaultType]
    fuzzy_rewrite: Union[str, DefaultType]
    fuzzy_transpositions: Union[bool, DefaultType]
    max_expansions: Union[int, DefaultType]
    minimum_should_match: Union[int, str, DefaultType]
    operator: Union[Literal["and", "or"], DefaultType]
    prefix_length: Union[int, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        fuzziness: Union[str, int, DefaultType] = DEFAULT,
        fuzzy_rewrite: Union[str, DefaultType] = DEFAULT,
        fuzzy_transpositions: Union[bool, DefaultType] = DEFAULT,
        max_expansions: Union[int, DefaultType] = DEFAULT,
        minimum_should_match: Union[int, str, DefaultType] = DEFAULT,
        operator: Union[Literal["and", "or"], DefaultType] = DEFAULT,
        prefix_length: Union[int, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if fuzziness is not DEFAULT:
            kwargs["fuzziness"] = fuzziness
        if fuzzy_rewrite is not DEFAULT:
            kwargs["fuzzy_rewrite"] = fuzzy_rewrite
        if fuzzy_transpositions is not DEFAULT:
            kwargs["fuzzy_transpositions"] = fuzzy_transpositions
        if max_expansions is not DEFAULT:
            kwargs["max_expansions"] = max_expansions
        if minimum_should_match is not DEFAULT:
            kwargs["minimum_should_match"] = minimum_should_match
        if operator is not DEFAULT:
            kwargs["operator"] = operator
        if prefix_length is not DEFAULT:
            kwargs["prefix_length"] = prefix_length
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class MatchPhrasePrefixQuery(AttrDict[Any]):
    """
    :arg query: (required) Text you wish to find in the provided field.
    :arg analyzer: Analyzer used to convert text in the query value into
        tokens.
    :arg max_expansions: Maximum number of terms to which the last
        provided term of the query value will expand. Defaults to `50` if
        omitted.
    :arg slop: Maximum number of positions allowed between matching
        tokens.
    :arg zero_terms_query: Indicates whether no documents are returned if
        the analyzer removes all tokens, such as when using a `stop`
        filter. Defaults to `none` if omitted.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    query: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    max_expansions: Union[int, DefaultType]
    slop: Union[int, DefaultType]
    zero_terms_query: Union[Literal["all", "none"], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        max_expansions: Union[int, DefaultType] = DEFAULT,
        slop: Union[int, DefaultType] = DEFAULT,
        zero_terms_query: Union[Literal["all", "none"], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if max_expansions is not DEFAULT:
            kwargs["max_expansions"] = max_expansions
        if slop is not DEFAULT:
            kwargs["slop"] = slop
        if zero_terms_query is not DEFAULT:
            kwargs["zero_terms_query"] = zero_terms_query
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class MatchPhraseQuery(AttrDict[Any]):
    """
    :arg query: (required) Query terms that are analyzed and turned into a
        phrase query.
    :arg analyzer: Analyzer used to convert the text in the query value
        into tokens.
    :arg slop: Maximum number of positions allowed between matching
        tokens.
    :arg zero_terms_query: Indicates whether no documents are returned if
        the `analyzer` removes all tokens, such as when using a `stop`
        filter. Defaults to `none` if omitted.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    query: Union[str, DefaultType]
    analyzer: Union[str, DefaultType]
    slop: Union[int, DefaultType]
    zero_terms_query: Union[Literal["all", "none"], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        slop: Union[int, DefaultType] = DEFAULT,
        zero_terms_query: Union[Literal["all", "none"], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if slop is not DEFAULT:
            kwargs["slop"] = slop
        if zero_terms_query is not DEFAULT:
            kwargs["zero_terms_query"] = zero_terms_query
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class MatchQuery(AttrDict[Any]):
    """
    :arg query: (required) Text, number, boolean value or date you wish to
        find in the provided field.
    :arg analyzer: Analyzer used to convert the text in the query value
        into tokens.
    :arg auto_generate_synonyms_phrase_query: If `true`, match phrase
        queries are automatically created for multi-term synonyms.
        Defaults to `True` if omitted.
    :arg cutoff_frequency:
    :arg fuzziness: Maximum edit distance allowed for matching.
    :arg fuzzy_rewrite: Method used to rewrite the query.
    :arg fuzzy_transpositions: If `true`, edits for fuzzy matching include
        transpositions of two adjacent characters (for example, `ab` to
        `ba`). Defaults to `True` if omitted.
    :arg lenient: If `true`, format-based errors, such as providing a text
        query value for a numeric field, are ignored.
    :arg max_expansions: Maximum number of terms to which the query will
        expand. Defaults to `50` if omitted.
    :arg minimum_should_match: Minimum number of clauses that must match
        for a document to be returned.
    :arg operator: Boolean logic used to interpret text in the query
        value. Defaults to `or` if omitted.
    :arg prefix_length: Number of beginning characters left unchanged for
        fuzzy matching.
    :arg zero_terms_query: Indicates whether no documents are returned if
        the `analyzer` removes all tokens, such as when using a `stop`
        filter. Defaults to `none` if omitted.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    query: Union[str, float, bool, DefaultType]
    analyzer: Union[str, DefaultType]
    auto_generate_synonyms_phrase_query: Union[bool, DefaultType]
    cutoff_frequency: Union[float, DefaultType]
    fuzziness: Union[str, int, DefaultType]
    fuzzy_rewrite: Union[str, DefaultType]
    fuzzy_transpositions: Union[bool, DefaultType]
    lenient: Union[bool, DefaultType]
    max_expansions: Union[int, DefaultType]
    minimum_should_match: Union[int, str, DefaultType]
    operator: Union[Literal["and", "or"], DefaultType]
    prefix_length: Union[int, DefaultType]
    zero_terms_query: Union[Literal["all", "none"], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        query: Union[str, float, bool, DefaultType] = DEFAULT,
        analyzer: Union[str, DefaultType] = DEFAULT,
        auto_generate_synonyms_phrase_query: Union[bool, DefaultType] = DEFAULT,
        cutoff_frequency: Union[float, DefaultType] = DEFAULT,
        fuzziness: Union[str, int, DefaultType] = DEFAULT,
        fuzzy_rewrite: Union[str, DefaultType] = DEFAULT,
        fuzzy_transpositions: Union[bool, DefaultType] = DEFAULT,
        lenient: Union[bool, DefaultType] = DEFAULT,
        max_expansions: Union[int, DefaultType] = DEFAULT,
        minimum_should_match: Union[int, str, DefaultType] = DEFAULT,
        operator: Union[Literal["and", "or"], DefaultType] = DEFAULT,
        prefix_length: Union[int, DefaultType] = DEFAULT,
        zero_terms_query: Union[Literal["all", "none"], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if query is not DEFAULT:
            kwargs["query"] = query
        if analyzer is not DEFAULT:
            kwargs["analyzer"] = analyzer
        if auto_generate_synonyms_phrase_query is not DEFAULT:
            kwargs["auto_generate_synonyms_phrase_query"] = (
                auto_generate_synonyms_phrase_query
            )
        if cutoff_frequency is not DEFAULT:
            kwargs["cutoff_frequency"] = cutoff_frequency
        if fuzziness is not DEFAULT:
            kwargs["fuzziness"] = fuzziness
        if fuzzy_rewrite is not DEFAULT:
            kwargs["fuzzy_rewrite"] = fuzzy_rewrite
        if fuzzy_transpositions is not DEFAULT:
            kwargs["fuzzy_transpositions"] = fuzzy_transpositions
        if lenient is not DEFAULT:
            kwargs["lenient"] = lenient
        if max_expansions is not DEFAULT:
            kwargs["max_expansions"] = max_expansions
        if minimum_should_match is not DEFAULT:
            kwargs["minimum_should_match"] = minimum_should_match
        if operator is not DEFAULT:
            kwargs["operator"] = operator
        if prefix_length is not DEFAULT:
            kwargs["prefix_length"] = prefix_length
        if zero_terms_query is not DEFAULT:
            kwargs["zero_terms_query"] = zero_terms_query
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class MinHashTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg bucket_count: Number of buckets to which hashes are assigned.
        Defaults to `512`.
    :arg hash_count: Number of ways to hash each token in the stream.
        Defaults to `1`.
    :arg hash_set_size: Number of hashes to keep from each bucket.
        Defaults to `1`. Hashes are retained by ascending size, starting
        with the bucket’s smallest hash first.
    :arg with_rotation: If `true`, the filter fills empty buckets with the
        value of the first non-empty bucket to its circular right if the
        `hash_set_size` is `1`. If the `bucket_count` argument is greater
        than 1, this parameter defaults to `true`. Otherwise, this
        parameter defaults to `false`.
    :arg version:
    """

    type: Any
    bucket_count: Union[int, DefaultType]
    hash_count: Union[int, DefaultType]
    hash_set_size: Union[int, DefaultType]
    with_rotation: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        bucket_count: Union[int, DefaultType] = DEFAULT,
        hash_count: Union[int, DefaultType] = DEFAULT,
        hash_set_size: Union[int, DefaultType] = DEFAULT,
        with_rotation: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if bucket_count is not DEFAULT:
            kwargs["bucket_count"] = bucket_count
        if hash_count is not DEFAULT:
            kwargs["hash_count"] = hash_count
        if hash_set_size is not DEFAULT:
            kwargs["hash_set_size"] = hash_set_size
        if with_rotation is not DEFAULT:
            kwargs["with_rotation"] = with_rotation
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class MultiTermLookup(AttrDict[Any]):
    """
    :arg field: A field from which to retrieve terms. It is required if
        `script` is not provided.
    :arg script: A script to calculate terms to aggregate on. It is
        required if `field` is not provided.
    :arg missing: The value to apply to documents that do not have a
        value. By default, documents without a value are ignored.
    """

    field: Union[str, InstrumentedField, DefaultType]
    script: Union["Script", Dict[str, Any], DefaultType]
    missing: Union[str, int, float, bool, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        missing: Union[str, int, float, bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if script is not DEFAULT:
            kwargs["script"] = script
        if missing is not DEFAULT:
            kwargs["missing"] = missing
        super().__init__(kwargs)


class MultiplexerTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg filters: (required) A list of token filters to apply to incoming
        tokens.
    :arg preserve_original: If `true` (the default) then emit the original
        token in addition to the filtered tokens.
    :arg version:
    """

    type: Any
    filters: Union[Sequence[str], DefaultType]
    preserve_original: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        filters: Union[Sequence[str], DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if filters is not DEFAULT:
            kwargs["filters"] = filters
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class MutualInformationHeuristic(AttrDict[Any]):
    """
    :arg background_is_superset: Set to `false` if you defined a custom
        background filter that represents a different set of documents
        that you want to compare to.
    :arg include_negatives: Set to `false` to filter out the terms that
        appear less often in the subset than in documents outside the
        subset.
    """

    background_is_superset: Union[bool, DefaultType]
    include_negatives: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        background_is_superset: Union[bool, DefaultType] = DEFAULT,
        include_negatives: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if background_is_superset is not DEFAULT:
            kwargs["background_is_superset"] = background_is_superset
        if include_negatives is not DEFAULT:
            kwargs["include_negatives"] = include_negatives
        super().__init__(kwargs)


class NGramTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_gram: Maximum length of characters in a gram. Defaults to
        `2`.
    :arg min_gram: Minimum length of characters in a gram. Defaults to
        `1`.
    :arg preserve_original: Emits original token when set to `true`.
        Defaults to `false`.
    :arg version:
    """

    type: Any
    max_gram: Union[int, DefaultType]
    min_gram: Union[int, DefaultType]
    preserve_original: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_gram: Union[int, DefaultType] = DEFAULT,
        min_gram: Union[int, DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_gram is not DEFAULT:
            kwargs["max_gram"] = max_gram
        if min_gram is not DEFAULT:
            kwargs["min_gram"] = min_gram
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class NGramTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg custom_token_chars:
    :arg max_gram:
    :arg min_gram:
    :arg token_chars:
    :arg version:
    """

    type: Any
    custom_token_chars: Union[str, DefaultType]
    max_gram: Union[int, DefaultType]
    min_gram: Union[int, DefaultType]
    token_chars: Union[
        Sequence[
            Literal["letter", "digit", "whitespace", "punctuation", "symbol", "custom"]
        ],
        DefaultType,
    ]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        custom_token_chars: Union[str, DefaultType] = DEFAULT,
        max_gram: Union[int, DefaultType] = DEFAULT,
        min_gram: Union[int, DefaultType] = DEFAULT,
        token_chars: Union[
            Sequence[
                Literal[
                    "letter", "digit", "whitespace", "punctuation", "symbol", "custom"
                ]
            ],
            DefaultType,
        ] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if custom_token_chars is not DEFAULT:
            kwargs["custom_token_chars"] = custom_token_chars
        if max_gram is not DEFAULT:
            kwargs["max_gram"] = max_gram
        if min_gram is not DEFAULT:
            kwargs["min_gram"] = min_gram
        if token_chars is not DEFAULT:
            kwargs["token_chars"] = token_chars
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class NestedSortValue(AttrDict[Any]):
    """
    :arg path: (required)
    :arg filter:
    :arg max_children:
    :arg nested:
    """

    path: Union[str, InstrumentedField, DefaultType]
    filter: Union[Query, DefaultType]
    max_children: Union[int, DefaultType]
    nested: Union["NestedSortValue", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        path: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        filter: Union[Query, DefaultType] = DEFAULT,
        max_children: Union[int, DefaultType] = DEFAULT,
        nested: Union["NestedSortValue", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if path is not DEFAULT:
            kwargs["path"] = str(path)
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        if max_children is not DEFAULT:
            kwargs["max_children"] = max_children
        if nested is not DEFAULT:
            kwargs["nested"] = nested
        super().__init__(kwargs)


class NoriPartOfSpeechTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg stoptags: An array of part-of-speech tags that should be removed.
    :arg version:
    """

    type: Any
    stoptags: Union[Sequence[str], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        stoptags: Union[Sequence[str], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if stoptags is not DEFAULT:
            kwargs["stoptags"] = stoptags
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class NoriTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg decompound_mode:
    :arg discard_punctuation:
    :arg user_dictionary:
    :arg user_dictionary_rules:
    :arg version:
    """

    type: Any
    decompound_mode: Union[Literal["discard", "none", "mixed"], DefaultType]
    discard_punctuation: Union[bool, DefaultType]
    user_dictionary: Union[str, DefaultType]
    user_dictionary_rules: Union[Sequence[str], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        decompound_mode: Union[
            Literal["discard", "none", "mixed"], DefaultType
        ] = DEFAULT,
        discard_punctuation: Union[bool, DefaultType] = DEFAULT,
        user_dictionary: Union[str, DefaultType] = DEFAULT,
        user_dictionary_rules: Union[Sequence[str], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if decompound_mode is not DEFAULT:
            kwargs["decompound_mode"] = decompound_mode
        if discard_punctuation is not DEFAULT:
            kwargs["discard_punctuation"] = discard_punctuation
        if user_dictionary is not DEFAULT:
            kwargs["user_dictionary"] = user_dictionary
        if user_dictionary_rules is not DEFAULT:
            kwargs["user_dictionary_rules"] = user_dictionary_rules
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class NumericFielddata(AttrDict[Any]):
    """
    :arg format: (required)
    """

    format: Union[Literal["array", "disabled"], DefaultType]

    def __init__(
        self,
        *,
        format: Union[Literal["array", "disabled"], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if format is not DEFAULT:
            kwargs["format"] = format
        super().__init__(kwargs)


class PValueHeuristic(AttrDict[Any]):
    """
    :arg background_is_superset:
    :arg normalize_above: Should the results be normalized when above the
        given value. Allows for consistent significance results at various
        scales. Note: `0` is a special value which means no normalization
    """

    background_is_superset: Union[bool, DefaultType]
    normalize_above: Union[int, DefaultType]

    def __init__(
        self,
        *,
        background_is_superset: Union[bool, DefaultType] = DEFAULT,
        normalize_above: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if background_is_superset is not DEFAULT:
            kwargs["background_is_superset"] = background_is_superset
        if normalize_above is not DEFAULT:
            kwargs["normalize_above"] = normalize_above
        super().__init__(kwargs)


class PathHierarchyTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg buffer_size:
    :arg delimiter:
    :arg replacement:
    :arg reverse:
    :arg skip:
    :arg version:
    """

    type: Any
    buffer_size: Any
    delimiter: Union[str, DefaultType]
    replacement: Union[str, DefaultType]
    reverse: Any
    skip: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        buffer_size: Any = DEFAULT,
        delimiter: Union[str, DefaultType] = DEFAULT,
        replacement: Union[str, DefaultType] = DEFAULT,
        reverse: Any = DEFAULT,
        skip: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if buffer_size is not DEFAULT:
            kwargs["buffer_size"] = buffer_size
        if delimiter is not DEFAULT:
            kwargs["delimiter"] = delimiter
        if replacement is not DEFAULT:
            kwargs["replacement"] = replacement
        if reverse is not DEFAULT:
            kwargs["reverse"] = reverse
        if skip is not DEFAULT:
            kwargs["skip"] = skip
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PatternCaptureTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg patterns: (required) A list of regular expressions to match.
    :arg preserve_original: If set to `true` (the default) it will emit
        the original token.
    :arg version:
    """

    type: Any
    patterns: Union[Sequence[str], DefaultType]
    preserve_original: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        patterns: Union[Sequence[str], DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if patterns is not DEFAULT:
            kwargs["patterns"] = patterns
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PatternReplaceCharFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg pattern: (required)
    :arg flags:
    :arg replacement:
    :arg version:
    """

    type: Any
    pattern: Union[str, DefaultType]
    flags: Union[str, DefaultType]
    replacement: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        pattern: Union[str, DefaultType] = DEFAULT,
        flags: Union[str, DefaultType] = DEFAULT,
        replacement: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if flags is not DEFAULT:
            kwargs["flags"] = flags
        if replacement is not DEFAULT:
            kwargs["replacement"] = replacement
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PatternReplaceTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg pattern: (required) Regular expression, written in Java’s regular
        expression syntax. The filter replaces token substrings matching
        this pattern with the substring in the `replacement` parameter.
    :arg all: If `true`, all substrings matching the pattern parameter’s
        regular expression are replaced. If `false`, the filter replaces
        only the first matching substring in each token. Defaults to
        `true`.
    :arg flags:
    :arg replacement: Replacement substring. Defaults to an empty
        substring (`""`).
    :arg version:
    """

    type: Any
    pattern: Union[str, DefaultType]
    all: Union[bool, DefaultType]
    flags: Union[str, DefaultType]
    replacement: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        pattern: Union[str, DefaultType] = DEFAULT,
        all: Union[bool, DefaultType] = DEFAULT,
        flags: Union[str, DefaultType] = DEFAULT,
        replacement: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if all is not DEFAULT:
            kwargs["all"] = all
        if flags is not DEFAULT:
            kwargs["flags"] = flags
        if replacement is not DEFAULT:
            kwargs["replacement"] = replacement
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PatternTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg flags:
    :arg group:
    :arg pattern:
    :arg version:
    """

    type: Any
    flags: Union[str, DefaultType]
    group: Union[int, DefaultType]
    pattern: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        flags: Union[str, DefaultType] = DEFAULT,
        group: Union[int, DefaultType] = DEFAULT,
        pattern: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if flags is not DEFAULT:
            kwargs["flags"] = flags
        if group is not DEFAULT:
            kwargs["group"] = group
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PercentageScoreHeuristic(AttrDict[Any]):
    pass


class PersianNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PersianStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PhoneticTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg encoder: (required)
    :arg languageset:
    :arg max_code_len:
    :arg name_type:
    :arg replace:
    :arg rule_type:
    :arg version:
    """

    type: Any
    encoder: Union[
        Literal[
            "metaphone",
            "double_metaphone",
            "soundex",
            "refined_soundex",
            "caverphone1",
            "caverphone2",
            "cologne",
            "nysiis",
            "koelnerphonetik",
            "haasephonetik",
            "beider_morse",
            "daitch_mokotoff",
        ],
        DefaultType,
    ]
    languageset: Union[
        Literal[
            "any",
            "common",
            "cyrillic",
            "english",
            "french",
            "german",
            "hebrew",
            "hungarian",
            "polish",
            "romanian",
            "russian",
            "spanish",
        ],
        Sequence[
            Literal[
                "any",
                "common",
                "cyrillic",
                "english",
                "french",
                "german",
                "hebrew",
                "hungarian",
                "polish",
                "romanian",
                "russian",
                "spanish",
            ]
        ],
        DefaultType,
    ]
    max_code_len: Union[int, DefaultType]
    name_type: Union[Literal["generic", "ashkenazi", "sephardic"], DefaultType]
    replace: Union[bool, DefaultType]
    rule_type: Union[Literal["approx", "exact"], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        encoder: Union[
            Literal[
                "metaphone",
                "double_metaphone",
                "soundex",
                "refined_soundex",
                "caverphone1",
                "caverphone2",
                "cologne",
                "nysiis",
                "koelnerphonetik",
                "haasephonetik",
                "beider_morse",
                "daitch_mokotoff",
            ],
            DefaultType,
        ] = DEFAULT,
        languageset: Union[
            Literal[
                "any",
                "common",
                "cyrillic",
                "english",
                "french",
                "german",
                "hebrew",
                "hungarian",
                "polish",
                "romanian",
                "russian",
                "spanish",
            ],
            Sequence[
                Literal[
                    "any",
                    "common",
                    "cyrillic",
                    "english",
                    "french",
                    "german",
                    "hebrew",
                    "hungarian",
                    "polish",
                    "romanian",
                    "russian",
                    "spanish",
                ]
            ],
            DefaultType,
        ] = DEFAULT,
        max_code_len: Union[int, DefaultType] = DEFAULT,
        name_type: Union[
            Literal["generic", "ashkenazi", "sephardic"], DefaultType
        ] = DEFAULT,
        replace: Union[bool, DefaultType] = DEFAULT,
        rule_type: Union[Literal["approx", "exact"], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if encoder is not DEFAULT:
            kwargs["encoder"] = encoder
        if languageset is not DEFAULT:
            kwargs["languageset"] = languageset
        if max_code_len is not DEFAULT:
            kwargs["max_code_len"] = max_code_len
        if name_type is not DEFAULT:
            kwargs["name_type"] = name_type
        if replace is not DEFAULT:
            kwargs["replace"] = replace
        if rule_type is not DEFAULT:
            kwargs["rule_type"] = rule_type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PinnedDoc(AttrDict[Any]):
    """
    :arg _id: (required) The unique document ID.
    :arg _index: The index that contains the document.
    """

    _id: Union[str, DefaultType]
    _index: Union[str, DefaultType]

    def __init__(
        self,
        *,
        _id: Union[str, DefaultType] = DEFAULT,
        _index: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if _id is not DEFAULT:
            kwargs["_id"] = _id
        if _index is not DEFAULT:
            kwargs["_index"] = _index
        super().__init__(kwargs)


class PolishStemTokenFilter(AttrDict[Any]):
    """
    Stems Polish words with the Stempel stemmer, provided by the
    `analysis-stempel` plugin. The token filter is not configurable.

    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PolishStopTokenFilter(AttrDict[Any]):
    """
    Removes Polish stop words, along with any custom stop words, provided
    by the `analysis-stempel` plugin.

    :arg type: (required)
    :arg stopwords: The stop words to remove. This filter supports only
        the `_polish_` predefined list. Use `_none_` for no stop words, or
        an array of stop words that can include `_polish_` to add the
        predefined list to custom stop words. Defaults to `_polish_`.
        Defaults to `_polish_` if omitted.
    :arg stopwords_path: The path to a file that contains a list of stop
        words to remove. This path must be absolute or relative to the
        `config` location, and the file must be UTF-8 encoded. Each stop
        word in the file must be separated by a line break.
    :arg ignore_case: If `true`, stop word matching is case insensitive.
    :arg remove_trailing: If `true`, the last token of a stream is removed
        if it's a stop word. Defaults to `True` if omitted.
    :arg version:
    """

    type: Any
    stopwords: Union[
        Literal[
            "_arabic_",
            "_armenian_",
            "_basque_",
            "_bengali_",
            "_brazilian_",
            "_bulgarian_",
            "_catalan_",
            "_czech_",
            "_danish_",
            "_dutch_",
            "_english_",
            "_estonian_",
            "_finnish_",
            "_french_",
            "_galician_",
            "_german_",
            "_greek_",
            "_hindi_",
            "_hungarian_",
            "_indonesian_",
            "_irish_",
            "_italian_",
            "_latvian_",
            "_lithuanian_",
            "_norwegian_",
            "_persian_",
            "_portuguese_",
            "_romanian_",
            "_russian_",
            "_serbian_",
            "_sorani_",
            "_spanish_",
            "_swedish_",
            "_thai_",
            "_turkish_",
            "_none_",
        ],
        Sequence[str],
        DefaultType,
    ]
    stopwords_path: Union[str, DefaultType]
    ignore_case: Union[bool, DefaultType]
    remove_trailing: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        stopwords: Union[
            Literal[
                "_arabic_",
                "_armenian_",
                "_basque_",
                "_bengali_",
                "_brazilian_",
                "_bulgarian_",
                "_catalan_",
                "_czech_",
                "_danish_",
                "_dutch_",
                "_english_",
                "_estonian_",
                "_finnish_",
                "_french_",
                "_galician_",
                "_german_",
                "_greek_",
                "_hindi_",
                "_hungarian_",
                "_indonesian_",
                "_irish_",
                "_italian_",
                "_latvian_",
                "_lithuanian_",
                "_norwegian_",
                "_persian_",
                "_portuguese_",
                "_romanian_",
                "_russian_",
                "_serbian_",
                "_sorani_",
                "_spanish_",
                "_swedish_",
                "_thai_",
                "_turkish_",
                "_none_",
            ],
            Sequence[str],
            DefaultType,
        ] = DEFAULT,
        stopwords_path: Union[str, DefaultType] = DEFAULT,
        ignore_case: Union[bool, DefaultType] = DEFAULT,
        remove_trailing: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if stopwords is not DEFAULT:
            kwargs["stopwords"] = stopwords
        if stopwords_path is not DEFAULT:
            kwargs["stopwords_path"] = stopwords_path
        if ignore_case is not DEFAULT:
            kwargs["ignore_case"] = ignore_case
        if remove_trailing is not DEFAULT:
            kwargs["remove_trailing"] = remove_trailing
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PorterStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PredicateTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg script: (required) Script containing a condition used to filter
        incoming tokens. Only tokens that match this script are included
        in the output.
    :arg version:
    """

    type: Any
    script: Union["Script", Dict[str, Any], DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if script is not DEFAULT:
            kwargs["script"] = script
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class PrefixQuery(AttrDict[Any]):
    """
    :arg value: (required) Beginning characters of terms you wish to find
        in the provided field.
    :arg rewrite: Method used to rewrite the query.
    :arg case_insensitive: Allows case insensitive matching of the value
        with the indexed field values when set to `true`. Default is
        `false` which means the case sensitivity of matching depends on
        the underlying field’s mapping.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    value: Union[str, DefaultType]
    rewrite: Union[str, DefaultType]
    case_insensitive: Union[bool, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        value: Union[str, DefaultType] = DEFAULT,
        rewrite: Union[str, DefaultType] = DEFAULT,
        case_insensitive: Union[bool, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if value is not DEFAULT:
            kwargs["value"] = value
        if rewrite is not DEFAULT:
            kwargs["rewrite"] = rewrite
        if case_insensitive is not DEFAULT:
            kwargs["case_insensitive"] = case_insensitive
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class QueryVectorBuilder(AttrDict[Any]):
    """
    :arg embedding:
    :arg text_embedding:
    :arg lookup: Lookup a vector from an existing document. Must reference
        a dense_vector field and a single value.
    """

    embedding: Union["Embedding", Dict[str, Any], DefaultType]
    text_embedding: Union["TextEmbedding", Dict[str, Any], DefaultType]
    lookup: Union["LookupQueryVectorBuilder", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        embedding: Union["Embedding", Dict[str, Any], DefaultType] = DEFAULT,
        text_embedding: Union["TextEmbedding", Dict[str, Any], DefaultType] = DEFAULT,
        lookup: Union[
            "LookupQueryVectorBuilder", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if embedding is not DEFAULT:
            kwargs["embedding"] = embedding
        if text_embedding is not DEFAULT:
            kwargs["text_embedding"] = text_embedding
        if lookup is not DEFAULT:
            kwargs["lookup"] = lookup
        super().__init__(kwargs)


class RankFeatureFunctionLinear(AttrDict[Any]):
    pass


class RankFeatureFunctionLogarithm(AttrDict[Any]):
    """
    :arg scaling_factor: (required) Configurable scaling factor.
    """

    scaling_factor: Union[float, DefaultType]

    def __init__(
        self, *, scaling_factor: Union[float, DefaultType] = DEFAULT, **kwargs: Any
    ):
        if scaling_factor is not DEFAULT:
            kwargs["scaling_factor"] = scaling_factor
        super().__init__(kwargs)


class RankFeatureFunctionSaturation(AttrDict[Any]):
    """
    :arg pivot: Configurable pivot value so that the result will be less
        than 0.5.
    """

    pivot: Union[float, DefaultType]

    def __init__(self, *, pivot: Union[float, DefaultType] = DEFAULT, **kwargs: Any):
        if pivot is not DEFAULT:
            kwargs["pivot"] = pivot
        super().__init__(kwargs)


class RankFeatureFunctionSigmoid(AttrDict[Any]):
    """
    :arg pivot: (required) Configurable pivot value so that the result
        will be less than 0.5.
    :arg exponent: (required) Configurable Exponent.
    """

    pivot: Union[float, DefaultType]
    exponent: Union[float, DefaultType]

    def __init__(
        self,
        *,
        pivot: Union[float, DefaultType] = DEFAULT,
        exponent: Union[float, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if pivot is not DEFAULT:
            kwargs["pivot"] = pivot
        if exponent is not DEFAULT:
            kwargs["exponent"] = exponent
        super().__init__(kwargs)


class RegexpQuery(AttrDict[Any]):
    """
    :arg value: (required) Regular expression for terms you wish to find
        in the provided field.
    :arg case_insensitive: Allows case insensitive matching of the regular
        expression value with the indexed field values when set to `true`.
        When `false`, case sensitivity of matching depends on the
        underlying field’s mapping.
    :arg flags: Enables optional operators for the regular expression.
    :arg max_determinized_states: Maximum number of automaton states
        required for the query. Defaults to `10000` if omitted.
    :arg rewrite: Method used to rewrite the query.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    value: Union[str, DefaultType]
    case_insensitive: Union[bool, DefaultType]
    flags: Union[str, DefaultType]
    max_determinized_states: Union[int, DefaultType]
    rewrite: Union[str, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        value: Union[str, DefaultType] = DEFAULT,
        case_insensitive: Union[bool, DefaultType] = DEFAULT,
        flags: Union[str, DefaultType] = DEFAULT,
        max_determinized_states: Union[int, DefaultType] = DEFAULT,
        rewrite: Union[str, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if value is not DEFAULT:
            kwargs["value"] = value
        if case_insensitive is not DEFAULT:
            kwargs["case_insensitive"] = case_insensitive
        if flags is not DEFAULT:
            kwargs["flags"] = flags
        if max_determinized_states is not DEFAULT:
            kwargs["max_determinized_states"] = max_determinized_states
        if rewrite is not DEFAULT:
            kwargs["rewrite"] = rewrite
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class RegressionInferenceOptions(AttrDict[Any]):
    """
    :arg results_field: The field that is added to incoming documents to
        contain the inference prediction. Defaults to predicted_value.
    :arg num_top_feature_importance_values: Specifies the maximum number
        of feature importance values per document.
    """

    results_field: Union[str, InstrumentedField, DefaultType]
    num_top_feature_importance_values: Union[int, DefaultType]

    def __init__(
        self,
        *,
        results_field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        num_top_feature_importance_values: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if results_field is not DEFAULT:
            kwargs["results_field"] = str(results_field)
        if num_top_feature_importance_values is not DEFAULT:
            kwargs["num_top_feature_importance_values"] = (
                num_top_feature_importance_values
            )
        super().__init__(kwargs)


class RemoveDuplicatesTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class RescoreVector(AttrDict[Any]):
    """
    :arg oversample: (required) Applies the specified oversample factor to
        k on the approximate kNN search
    """

    oversample: Union[float, DefaultType]

    def __init__(
        self, *, oversample: Union[float, DefaultType] = DEFAULT, **kwargs: Any
    ):
        if oversample is not DEFAULT:
            kwargs["oversample"] = oversample
        super().__init__(kwargs)


class ReverseTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class RussianStemTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ScandinavianFoldingTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ScandinavianNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ScoreSort(AttrDict[Any]):
    """
    :arg order:
    """

    order: Union[Literal["asc", "desc"], DefaultType]

    def __init__(
        self,
        *,
        order: Union[Literal["asc", "desc"], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if order is not DEFAULT:
            kwargs["order"] = order
        super().__init__(kwargs)


class Script(AttrDict[Any]):
    """
    :arg source: The script source.
    :arg id: The `id` for a stored script.
    :arg params: Specifies any named parameters that are passed into the
        script as variables. Use parameters instead of hard-coded values
        to decrease compile time.
    :arg lang: Specifies the language the script is written in. Defaults
        to `painless` if omitted.
    :arg options:
    """

    source: Union[str, Dict[str, Any], DefaultType]
    id: Union[str, DefaultType]
    params: Union[Mapping[str, Any], DefaultType]
    lang: Union[Literal["painless", "expression", "mustache", "java"], DefaultType]
    options: Union[Mapping[str, str], DefaultType]

    def __init__(
        self,
        *,
        source: Union[str, Dict[str, Any], DefaultType] = DEFAULT,
        id: Union[str, DefaultType] = DEFAULT,
        params: Union[Mapping[str, Any], DefaultType] = DEFAULT,
        lang: Union[
            Literal["painless", "expression", "mustache", "java"], DefaultType
        ] = DEFAULT,
        options: Union[Mapping[str, str], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if source is not DEFAULT:
            kwargs["source"] = source
        if id is not DEFAULT:
            kwargs["id"] = id
        if params is not DEFAULT:
            kwargs["params"] = params
        if lang is not DEFAULT:
            kwargs["lang"] = lang
        if options is not DEFAULT:
            kwargs["options"] = options
        super().__init__(kwargs)


class ScriptField(AttrDict[Any]):
    """
    :arg script: (required)
    :arg ignore_failure:
    """

    script: Union["Script", Dict[str, Any], DefaultType]
    ignore_failure: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        ignore_failure: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if script is not DEFAULT:
            kwargs["script"] = script
        if ignore_failure is not DEFAULT:
            kwargs["ignore_failure"] = ignore_failure
        super().__init__(kwargs)


class ScriptSort(AttrDict[Any]):
    """
    :arg script: (required)
    :arg order:
    :arg type:
    :arg mode:
    :arg nested:
    """

    script: Union["Script", Dict[str, Any], DefaultType]
    order: Union[Literal["asc", "desc"], DefaultType]
    type: Union[Literal["string", "number", "version"], DefaultType]
    mode: Union[Literal["min", "max", "sum", "avg", "median"], DefaultType]
    nested: Union["NestedSortValue", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        order: Union[Literal["asc", "desc"], DefaultType] = DEFAULT,
        type: Union[Literal["string", "number", "version"], DefaultType] = DEFAULT,
        mode: Union[
            Literal["min", "max", "sum", "avg", "median"], DefaultType
        ] = DEFAULT,
        nested: Union["NestedSortValue", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if script is not DEFAULT:
            kwargs["script"] = script
        if order is not DEFAULT:
            kwargs["order"] = order
        if type is not DEFAULT:
            kwargs["type"] = type
        if mode is not DEFAULT:
            kwargs["mode"] = mode
        if nested is not DEFAULT:
            kwargs["nested"] = nested
        super().__init__(kwargs)


class ScriptedHeuristic(AttrDict[Any]):
    """
    :arg script: (required)
    """

    script: Union["Script", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if script is not DEFAULT:
            kwargs["script"] = script
        super().__init__(kwargs)


class SemanticTextIndexOptions(AttrDict[Any]):
    """
    :arg dense_vector:
    :arg sparse_vector:
    """

    dense_vector: Union["DenseVectorIndexOptions", Dict[str, Any], DefaultType]
    sparse_vector: Union["SparseVectorIndexOptions", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        dense_vector: Union[
            "DenseVectorIndexOptions", Dict[str, Any], DefaultType
        ] = DEFAULT,
        sparse_vector: Union[
            "SparseVectorIndexOptions", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if dense_vector is not DEFAULT:
            kwargs["dense_vector"] = dense_vector
        if sparse_vector is not DEFAULT:
            kwargs["sparse_vector"] = sparse_vector
        super().__init__(kwargs)


class SerbianNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class ShapeFieldQuery(AttrDict[Any]):
    """
    :arg indexed_shape: Queries using a pre-indexed shape.
    :arg relation: Spatial relation between the query shape and the
        document shape.
    :arg shape: Queries using an inline shape definition in GeoJSON or
        Well Known Text (WKT) format.
    """

    indexed_shape: Union["FieldLookup", Dict[str, Any], DefaultType]
    relation: Union[
        Literal["intersects", "disjoint", "within", "contains"], DefaultType
    ]
    shape: Any

    def __init__(
        self,
        *,
        indexed_shape: Union["FieldLookup", Dict[str, Any], DefaultType] = DEFAULT,
        relation: Union[
            Literal["intersects", "disjoint", "within", "contains"], DefaultType
        ] = DEFAULT,
        shape: Any = DEFAULT,
        **kwargs: Any,
    ):
        if indexed_shape is not DEFAULT:
            kwargs["indexed_shape"] = indexed_shape
        if relation is not DEFAULT:
            kwargs["relation"] = relation
        if shape is not DEFAULT:
            kwargs["shape"] = shape
        super().__init__(kwargs)


class ShingleTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg filler_token: String used in shingles as a replacement for empty
        positions that do not contain a token. This filler token is only
        used in shingles, not original unigrams. Defaults to an underscore
        (`_`).
    :arg max_shingle_size: Maximum number of tokens to concatenate when
        creating shingles. Defaults to `2`.
    :arg min_shingle_size: Minimum number of tokens to concatenate when
        creating shingles. Defaults to `2`.
    :arg output_unigrams: If `true`, the output includes the original
        input tokens. If `false`, the output only includes shingles; the
        original input tokens are removed. Defaults to `true`.
    :arg output_unigrams_if_no_shingles: If `true`, the output includes
        the original input tokens only if no shingles are produced; if
        shingles are produced, the output only includes shingles. Defaults
        to `false`.
    :arg token_separator: Separator used to concatenate adjacent tokens to
        form a shingle. Defaults to a space (`" "`).
    :arg version:
    """

    type: Any
    filler_token: Union[str, DefaultType]
    max_shingle_size: Any
    min_shingle_size: Any
    output_unigrams: Union[bool, DefaultType]
    output_unigrams_if_no_shingles: Union[bool, DefaultType]
    token_separator: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        filler_token: Union[str, DefaultType] = DEFAULT,
        max_shingle_size: Any = DEFAULT,
        min_shingle_size: Any = DEFAULT,
        output_unigrams: Union[bool, DefaultType] = DEFAULT,
        output_unigrams_if_no_shingles: Union[bool, DefaultType] = DEFAULT,
        token_separator: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if filler_token is not DEFAULT:
            kwargs["filler_token"] = filler_token
        if max_shingle_size is not DEFAULT:
            kwargs["max_shingle_size"] = max_shingle_size
        if min_shingle_size is not DEFAULT:
            kwargs["min_shingle_size"] = min_shingle_size
        if output_unigrams is not DEFAULT:
            kwargs["output_unigrams"] = output_unigrams
        if output_unigrams_if_no_shingles is not DEFAULT:
            kwargs["output_unigrams_if_no_shingles"] = output_unigrams_if_no_shingles
        if token_separator is not DEFAULT:
            kwargs["token_separator"] = token_separator
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SimplePatternSplitTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg pattern:
    :arg version:
    """

    type: Any
    pattern: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        pattern: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SimplePatternTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg pattern:
    :arg version:
    """

    type: Any
    pattern: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        pattern: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if pattern is not DEFAULT:
            kwargs["pattern"] = pattern
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SmartcnSentenceTokenizer(AttrDict[Any]):
    """
    Legacy alias of the `smartcn_tokenizer` tokenizer, kept for backward
    compatibility. Use `smartcn_tokenizer` instead.

    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SmartcnStopTokenFilter(AttrDict[Any]):
    """
    Removes the stop words that the `smartcn` analyzer uses, along with
    any custom stop words, provided by the `analysis-smartcn` plugin.

    :arg type: (required)
    :arg stopwords: The stop words to remove. This filter supports only
        the `_smartcn_` predefined list. Use `_none_` for no stop words,
        or an array of stop words that can include `_smartcn_` to add the
        predefined list to custom stop words. Defaults to `_smartcn_`.
        Defaults to `_smartcn_` if omitted.
    :arg stopwords_path: The path to a file that contains a list of stop
        words to remove. This path must be absolute or relative to the
        `config` location, and the file must be UTF-8 encoded. Each stop
        word in the file must be separated by a line break.
    :arg ignore_case: If `true`, stop word matching is case insensitive.
    :arg remove_trailing: If `true`, the last token of a stream is removed
        if it's a stop word. Defaults to `True` if omitted.
    :arg version:
    """

    type: Any
    stopwords: Union[
        Literal[
            "_arabic_",
            "_armenian_",
            "_basque_",
            "_bengali_",
            "_brazilian_",
            "_bulgarian_",
            "_catalan_",
            "_czech_",
            "_danish_",
            "_dutch_",
            "_english_",
            "_estonian_",
            "_finnish_",
            "_french_",
            "_galician_",
            "_german_",
            "_greek_",
            "_hindi_",
            "_hungarian_",
            "_indonesian_",
            "_irish_",
            "_italian_",
            "_latvian_",
            "_lithuanian_",
            "_norwegian_",
            "_persian_",
            "_portuguese_",
            "_romanian_",
            "_russian_",
            "_serbian_",
            "_sorani_",
            "_spanish_",
            "_swedish_",
            "_thai_",
            "_turkish_",
            "_none_",
        ],
        Sequence[str],
        DefaultType,
    ]
    stopwords_path: Union[str, DefaultType]
    ignore_case: Union[bool, DefaultType]
    remove_trailing: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        stopwords: Union[
            Literal[
                "_arabic_",
                "_armenian_",
                "_basque_",
                "_bengali_",
                "_brazilian_",
                "_bulgarian_",
                "_catalan_",
                "_czech_",
                "_danish_",
                "_dutch_",
                "_english_",
                "_estonian_",
                "_finnish_",
                "_french_",
                "_galician_",
                "_german_",
                "_greek_",
                "_hindi_",
                "_hungarian_",
                "_indonesian_",
                "_irish_",
                "_italian_",
                "_latvian_",
                "_lithuanian_",
                "_norwegian_",
                "_persian_",
                "_portuguese_",
                "_romanian_",
                "_russian_",
                "_serbian_",
                "_sorani_",
                "_spanish_",
                "_swedish_",
                "_thai_",
                "_turkish_",
                "_none_",
            ],
            Sequence[str],
            DefaultType,
        ] = DEFAULT,
        stopwords_path: Union[str, DefaultType] = DEFAULT,
        ignore_case: Union[bool, DefaultType] = DEFAULT,
        remove_trailing: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if stopwords is not DEFAULT:
            kwargs["stopwords"] = stopwords
        if stopwords_path is not DEFAULT:
            kwargs["stopwords_path"] = stopwords_path
        if ignore_case is not DEFAULT:
            kwargs["ignore_case"] = ignore_case
        if remove_trailing is not DEFAULT:
            kwargs["remove_trailing"] = remove_trailing
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SmartcnTokenizer(AttrDict[Any]):
    """
    Splits Simplified Chinese text into sentences and then into words,
    provided by the `analysis-smartcn` plugin. The tokenizer is not
    configurable.

    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SmartcnWordTokenFilter(AttrDict[Any]):
    """
    Legacy no-op token filter that returns tokens unchanged, kept for
    backward compatibility.

    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SnowballTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg language: Controls the language used by the stemmer.
    :arg version:
    """

    type: Any
    language: Union[
        Literal[
            "Arabic",
            "Armenian",
            "Basque",
            "Catalan",
            "Danish",
            "Dutch",
            "English",
            "Estonian",
            "Finnish",
            "French",
            "German",
            "German2",
            "Hungarian",
            "Italian",
            "Irish",
            "Kp",
            "Lithuanian",
            "Lovins",
            "Norwegian",
            "Porter",
            "Portuguese",
            "Romanian",
            "Russian",
            "Serbian",
            "Spanish",
            "Swedish",
            "Turkish",
        ],
        DefaultType,
    ]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        language: Union[
            Literal[
                "Arabic",
                "Armenian",
                "Basque",
                "Catalan",
                "Danish",
                "Dutch",
                "English",
                "Estonian",
                "Finnish",
                "French",
                "German",
                "German2",
                "Hungarian",
                "Italian",
                "Irish",
                "Kp",
                "Lithuanian",
                "Lovins",
                "Norwegian",
                "Porter",
                "Portuguese",
                "Romanian",
                "Russian",
                "Serbian",
                "Spanish",
                "Swedish",
                "Turkish",
            ],
            DefaultType,
        ] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if language is not DEFAULT:
            kwargs["language"] = language
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SoraniNormalizationTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SortOptions(AttrDict[Any]):
    """
    :arg _field: The field to use in this query.
    :arg _value: The query value for the field.
    :arg _score:
    :arg _doc:
    :arg _geo_distance:
    :arg _script:
    """

    _field: Union[str, "InstrumentedField", "DefaultType"]
    _value: Union["FieldSort", Dict[str, Any], "DefaultType"]
    _score: Union["ScoreSort", Dict[str, Any], DefaultType]
    _doc: Union["ScoreSort", Dict[str, Any], DefaultType]
    _geo_distance: Union["GeoDistanceSort", Dict[str, Any], DefaultType]
    _script: Union["ScriptSort", Dict[str, Any], DefaultType]

    def __init__(
        self,
        _field: Union[str, "InstrumentedField", "DefaultType"] = DEFAULT,
        _value: Union["FieldSort", Dict[str, Any], "DefaultType"] = DEFAULT,
        /,
        *,
        _score: Union["ScoreSort", Dict[str, Any], DefaultType] = DEFAULT,
        _doc: Union["ScoreSort", Dict[str, Any], DefaultType] = DEFAULT,
        _geo_distance: Union["GeoDistanceSort", Dict[str, Any], DefaultType] = DEFAULT,
        _script: Union["ScriptSort", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if _field is not DEFAULT:
            kwargs[str(_field)] = _value
        if _score is not DEFAULT:
            kwargs["_score"] = _score
        if _doc is not DEFAULT:
            kwargs["_doc"] = _doc
        if _geo_distance is not DEFAULT:
            kwargs["_geo_distance"] = _geo_distance
        if _script is not DEFAULT:
            kwargs["_script"] = _script
        super().__init__(kwargs)


class SourceFilter(AttrDict[Any]):
    """
    :arg exclude_vectors: If `true`, vector fields are excluded from the
        returned source.  This option takes precedence over `includes`:
        any vector field will remain excluded even if it matches an
        `includes` rule.
    :arg excludes: A list of fields to exclude from the returned source.
    :arg includes: A list of fields to include in the returned source.
    """

    exclude_vectors: Union[bool, DefaultType]
    excludes: Union[
        Union[str, InstrumentedField],
        Sequence[Union[str, InstrumentedField]],
        DefaultType,
    ]
    includes: Union[
        Union[str, InstrumentedField],
        Sequence[Union[str, InstrumentedField]],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        exclude_vectors: Union[bool, DefaultType] = DEFAULT,
        excludes: Union[
            Union[str, InstrumentedField],
            Sequence[Union[str, InstrumentedField]],
            DefaultType,
        ] = DEFAULT,
        includes: Union[
            Union[str, InstrumentedField],
            Sequence[Union[str, InstrumentedField]],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if exclude_vectors is not DEFAULT:
            kwargs["exclude_vectors"] = exclude_vectors
        if excludes is not DEFAULT:
            kwargs["excludes"] = str(excludes)
        if includes is not DEFAULT:
            kwargs["includes"] = str(includes)
        super().__init__(kwargs)


class SpanContainingQuery(AttrDict[Any]):
    """
    :arg big: (required) Can be any span query. Matching spans from `big`
        that contain matches from `little` are returned.
    :arg little: (required) Can be any span query. Matching spans from
        `big` that contain matches from `little` are returned.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    big: Union["SpanQuery", Dict[str, Any], DefaultType]
    little: Union["SpanQuery", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        big: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        little: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if big is not DEFAULT:
            kwargs["big"] = big
        if little is not DEFAULT:
            kwargs["little"] = little
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanFieldMaskingQuery(AttrDict[Any]):
    """
    :arg field: (required)
    :arg query: (required)
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    field: Union[str, InstrumentedField, DefaultType]
    query: Union["SpanQuery", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        query: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if query is not DEFAULT:
            kwargs["query"] = query
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanFirstQuery(AttrDict[Any]):
    """
    :arg end: (required) Controls the maximum end position permitted in a
        match.
    :arg match: (required) Can be any other span type query.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    end: Union[int, DefaultType]
    match: Union["SpanQuery", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        end: Union[int, DefaultType] = DEFAULT,
        match: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if end is not DEFAULT:
            kwargs["end"] = end
        if match is not DEFAULT:
            kwargs["match"] = match
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanMultiTermQuery(AttrDict[Any]):
    """
    :arg match: (required) Should be a multi term query (one of
        `wildcard`, `fuzzy`, `prefix`, `range`, or `regexp` query).
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    match: Union[Query, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        match: Union[Query, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if match is not DEFAULT:
            kwargs["match"] = match
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanNearQuery(AttrDict[Any]):
    """
    :arg clauses: (required) Array of one or more other span type queries.
    :arg in_order: Controls whether matches are required to be in-order.
    :arg slop: Controls the maximum number of intervening unmatched
        positions permitted.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    clauses: Union[Sequence["SpanQuery"], Sequence[Dict[str, Any]], DefaultType]
    in_order: Union[bool, DefaultType]
    slop: Union[int, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        clauses: Union[
            Sequence["SpanQuery"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        in_order: Union[bool, DefaultType] = DEFAULT,
        slop: Union[int, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if clauses is not DEFAULT:
            kwargs["clauses"] = clauses
        if in_order is not DEFAULT:
            kwargs["in_order"] = in_order
        if slop is not DEFAULT:
            kwargs["slop"] = slop
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanNotQuery(AttrDict[Any]):
    """
    :arg exclude: (required) Span query whose matches must not overlap
        those returned.
    :arg include: (required) Span query whose matches are filtered.
    :arg dist: The number of tokens from within the include span that
        can’t have overlap with the exclude span. Equivalent to setting
        both `pre` and `post`.
    :arg post: The number of tokens after the include span that can’t have
        overlap with the exclude span.
    :arg pre: The number of tokens before the include span that can’t have
        overlap with the exclude span.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    exclude: Union["SpanQuery", Dict[str, Any], DefaultType]
    include: Union["SpanQuery", Dict[str, Any], DefaultType]
    dist: Union[int, DefaultType]
    post: Union[int, DefaultType]
    pre: Union[int, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        exclude: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        include: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        dist: Union[int, DefaultType] = DEFAULT,
        post: Union[int, DefaultType] = DEFAULT,
        pre: Union[int, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if exclude is not DEFAULT:
            kwargs["exclude"] = exclude
        if include is not DEFAULT:
            kwargs["include"] = include
        if dist is not DEFAULT:
            kwargs["dist"] = dist
        if post is not DEFAULT:
            kwargs["post"] = post
        if pre is not DEFAULT:
            kwargs["pre"] = pre
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanOrQuery(AttrDict[Any]):
    """
    :arg clauses: (required) Array of one or more other span type queries.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    clauses: Union[Sequence["SpanQuery"], Sequence[Dict[str, Any]], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        clauses: Union[
            Sequence["SpanQuery"], Sequence[Dict[str, Any]], DefaultType
        ] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if clauses is not DEFAULT:
            kwargs["clauses"] = clauses
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanQuery(AttrDict[Any]):
    """
    :arg span_containing: Accepts a list of span queries, but only returns
        those spans which also match a second span query.
    :arg span_field_masking: Allows queries like `span_near` or `span_or`
        across different fields.
    :arg span_first: Accepts another span query whose matches must appear
        within the first N positions of the field.
    :arg span_gap:
    :arg span_multi: Wraps a `term`, `range`, `prefix`, `wildcard`,
        `regexp`, or `fuzzy` query.
    :arg span_near: Accepts multiple span queries whose matches must be
        within the specified distance of each other, and possibly in the
        same order.
    :arg span_not: Wraps another span query, and excludes any documents
        which match that query.
    :arg span_or: Combines multiple span queries and returns documents
        which match any of the specified queries.
    :arg span_term: The equivalent of the `term` query but for use with
        other span queries.
    :arg span_within: The result from a single span query is returned as
        long is its span falls within the spans returned by a list of
        other span queries.
    """

    span_containing: Union["SpanContainingQuery", Dict[str, Any], DefaultType]
    span_field_masking: Union["SpanFieldMaskingQuery", Dict[str, Any], DefaultType]
    span_first: Union["SpanFirstQuery", Dict[str, Any], DefaultType]
    span_gap: Union[Mapping[Union[str, InstrumentedField], int], DefaultType]
    span_multi: Union["SpanMultiTermQuery", Dict[str, Any], DefaultType]
    span_near: Union["SpanNearQuery", Dict[str, Any], DefaultType]
    span_not: Union["SpanNotQuery", Dict[str, Any], DefaultType]
    span_or: Union["SpanOrQuery", Dict[str, Any], DefaultType]
    span_term: Union[
        Mapping[Union[str, InstrumentedField], "SpanTermQuery"],
        Dict[str, Any],
        DefaultType,
    ]
    span_within: Union["SpanWithinQuery", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        span_containing: Union[
            "SpanContainingQuery", Dict[str, Any], DefaultType
        ] = DEFAULT,
        span_field_masking: Union[
            "SpanFieldMaskingQuery", Dict[str, Any], DefaultType
        ] = DEFAULT,
        span_first: Union["SpanFirstQuery", Dict[str, Any], DefaultType] = DEFAULT,
        span_gap: Union[
            Mapping[Union[str, InstrumentedField], int], DefaultType
        ] = DEFAULT,
        span_multi: Union["SpanMultiTermQuery", Dict[str, Any], DefaultType] = DEFAULT,
        span_near: Union["SpanNearQuery", Dict[str, Any], DefaultType] = DEFAULT,
        span_not: Union["SpanNotQuery", Dict[str, Any], DefaultType] = DEFAULT,
        span_or: Union["SpanOrQuery", Dict[str, Any], DefaultType] = DEFAULT,
        span_term: Union[
            Mapping[Union[str, InstrumentedField], "SpanTermQuery"],
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        span_within: Union["SpanWithinQuery", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if span_containing is not DEFAULT:
            kwargs["span_containing"] = span_containing
        if span_field_masking is not DEFAULT:
            kwargs["span_field_masking"] = span_field_masking
        if span_first is not DEFAULT:
            kwargs["span_first"] = span_first
        if span_gap is not DEFAULT:
            kwargs["span_gap"] = str(span_gap)
        if span_multi is not DEFAULT:
            kwargs["span_multi"] = span_multi
        if span_near is not DEFAULT:
            kwargs["span_near"] = span_near
        if span_not is not DEFAULT:
            kwargs["span_not"] = span_not
        if span_or is not DEFAULT:
            kwargs["span_or"] = span_or
        if span_term is not DEFAULT:
            kwargs["span_term"] = str(span_term)
        if span_within is not DEFAULT:
            kwargs["span_within"] = span_within
        super().__init__(kwargs)


class SpanTermQuery(AttrDict[Any]):
    """
    :arg value: (required)
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    value: Union[int, float, str, bool, None, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        value: Union[int, float, str, bool, None, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if value is not DEFAULT:
            kwargs["value"] = value
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SpanWithinQuery(AttrDict[Any]):
    """
    :arg big: (required) Can be any span query. Matching spans from
        `little` that are enclosed within `big` are returned.
    :arg little: (required) Can be any span query. Matching spans from
        `little` that are enclosed within `big` are returned.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    big: Union["SpanQuery", Dict[str, Any], DefaultType]
    little: Union["SpanQuery", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        big: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        little: Union["SpanQuery", Dict[str, Any], DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if big is not DEFAULT:
            kwargs["big"] = big
        if little is not DEFAULT:
            kwargs["little"] = little
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class SparseVectorIndexOptions(AttrDict[Any]):
    """
    :arg prune: Whether to perform pruning, omitting the non-significant
        tokens from the query to improve query performance. If prune is
        true but the pruning_config is not specified, pruning will occur
        but default values will be used. Default: false
    :arg pruning_config: Optional pruning configuration. If enabled, this
        will omit non-significant tokens from the query in order to
        improve query performance. This is only used if prune is set to
        true. If prune is set to true but pruning_config is not specified,
        default values will be used.
    """

    prune: Union[bool, DefaultType]
    pruning_config: Union["TokenPruningConfig", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        prune: Union[bool, DefaultType] = DEFAULT,
        pruning_config: Union[
            "TokenPruningConfig", Dict[str, Any], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if prune is not DEFAULT:
            kwargs["prune"] = prune
        if pruning_config is not DEFAULT:
            kwargs["pruning_config"] = pruning_config
        super().__init__(kwargs)


class StandardTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_token_length:
    :arg version:
    """

    type: Any
    max_token_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_token_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_token_length is not DEFAULT:
            kwargs["max_token_length"] = max_token_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class StemmerOverrideTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg rules: A list of mapping rules to use.
    :arg rules_path: A path (either relative to `config` location, or
        absolute) to a list of mappings.
    :arg version:
    """

    type: Any
    rules: Union[Sequence[str], DefaultType]
    rules_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        rules: Union[Sequence[str], DefaultType] = DEFAULT,
        rules_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if rules is not DEFAULT:
            kwargs["rules"] = rules
        if rules_path is not DEFAULT:
            kwargs["rules_path"] = rules_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class StemmerTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg language:
    :arg version:
    """

    type: Any
    language: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        language: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if language is not DEFAULT:
            kwargs["language"] = language
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class StopTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg ignore_case: If `true`, stop word matching is case insensitive.
        For example, if `true`, a stop word of the matches and removes
        `The`, `THE`, or `the`. Defaults to `false`.
    :arg remove_trailing: If `true`, the last token of a stream is removed
        if it’s a stop word. Defaults to `true`.
    :arg stopwords: Language value, such as `_arabic_` or `_thai_`.
        Defaults to `_english_`.
    :arg stopwords_path: Path to a file that contains a list of stop words
        to remove. This path must be absolute or relative to the `config`
        location, and the file must be UTF-8 encoded. Each stop word in
        the file must be separated by a line break.
    :arg version:
    """

    type: Any
    ignore_case: Union[bool, DefaultType]
    remove_trailing: Union[bool, DefaultType]
    stopwords: Union[
        Literal[
            "_arabic_",
            "_armenian_",
            "_basque_",
            "_bengali_",
            "_brazilian_",
            "_bulgarian_",
            "_catalan_",
            "_czech_",
            "_danish_",
            "_dutch_",
            "_english_",
            "_estonian_",
            "_finnish_",
            "_french_",
            "_galician_",
            "_german_",
            "_greek_",
            "_hindi_",
            "_hungarian_",
            "_indonesian_",
            "_irish_",
            "_italian_",
            "_latvian_",
            "_lithuanian_",
            "_norwegian_",
            "_persian_",
            "_portuguese_",
            "_romanian_",
            "_russian_",
            "_serbian_",
            "_sorani_",
            "_spanish_",
            "_swedish_",
            "_thai_",
            "_turkish_",
            "_none_",
        ],
        Sequence[str],
        DefaultType,
    ]
    stopwords_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        ignore_case: Union[bool, DefaultType] = DEFAULT,
        remove_trailing: Union[bool, DefaultType] = DEFAULT,
        stopwords: Union[
            Literal[
                "_arabic_",
                "_armenian_",
                "_basque_",
                "_bengali_",
                "_brazilian_",
                "_bulgarian_",
                "_catalan_",
                "_czech_",
                "_danish_",
                "_dutch_",
                "_english_",
                "_estonian_",
                "_finnish_",
                "_french_",
                "_galician_",
                "_german_",
                "_greek_",
                "_hindi_",
                "_hungarian_",
                "_indonesian_",
                "_irish_",
                "_italian_",
                "_latvian_",
                "_lithuanian_",
                "_norwegian_",
                "_persian_",
                "_portuguese_",
                "_romanian_",
                "_russian_",
                "_serbian_",
                "_sorani_",
                "_spanish_",
                "_swedish_",
                "_thai_",
                "_turkish_",
                "_none_",
            ],
            Sequence[str],
            DefaultType,
        ] = DEFAULT,
        stopwords_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if ignore_case is not DEFAULT:
            kwargs["ignore_case"] = ignore_case
        if remove_trailing is not DEFAULT:
            kwargs["remove_trailing"] = remove_trailing
        if stopwords is not DEFAULT:
            kwargs["stopwords"] = stopwords
        if stopwords_path is not DEFAULT:
            kwargs["stopwords_path"] = stopwords_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SuggestContext(AttrDict[Any]):
    """
    :arg name: (required)
    :arg type: (required)
    :arg path:
    :arg precision:
    """

    name: Union[str, DefaultType]
    type: Union[str, DefaultType]
    path: Union[str, InstrumentedField, DefaultType]
    precision: Union[int, str, DefaultType]

    def __init__(
        self,
        *,
        name: Union[str, DefaultType] = DEFAULT,
        type: Union[str, DefaultType] = DEFAULT,
        path: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        precision: Union[int, str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if name is not DEFAULT:
            kwargs["name"] = name
        if type is not DEFAULT:
            kwargs["type"] = type
        if path is not DEFAULT:
            kwargs["path"] = str(path)
        if precision is not DEFAULT:
            kwargs["precision"] = precision
        super().__init__(kwargs)


class SynonymGraphTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg expand: Expands definitions for equivalent synonym rules.
        Defaults to `true`.
    :arg format: Sets the synonym rules format.
    :arg lenient: If `true` ignores errors while parsing the synonym
        rules. It is important to note that only those synonym rules which
        cannot get parsed are ignored. Defaults to the value of the
        `updateable` setting.
    :arg synonyms: Used to define inline synonyms.
    :arg synonyms_path: Used to provide a synonym file. This path must be
        absolute or relative to the `config` location.
    :arg synonyms_set: Provide one or more synonym sets created through
        the Synonyms Management APIs. Maximum 100 sets per filter.
    :arg tokenizer: Controls the tokenizers that will be used to tokenize
        the synonym, this parameter is for backwards compatibility for
        indices that created before 6.0.
    :arg updateable: If `true` allows reloading search analyzers to pick
        up changes to synonym files. Only to be used for search analyzers.
        Defaults to `false`.
    :arg version:
    """

    type: Any
    expand: Union[bool, DefaultType]
    format: Union[Literal["solr", "wordnet"], DefaultType]
    lenient: Union[bool, DefaultType]
    synonyms: Union[Sequence[str], DefaultType]
    synonyms_path: Union[str, DefaultType]
    synonyms_set: Union[str, Sequence[str], DefaultType]
    tokenizer: Union[str, DefaultType]
    updateable: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        expand: Union[bool, DefaultType] = DEFAULT,
        format: Union[Literal["solr", "wordnet"], DefaultType] = DEFAULT,
        lenient: Union[bool, DefaultType] = DEFAULT,
        synonyms: Union[Sequence[str], DefaultType] = DEFAULT,
        synonyms_path: Union[str, DefaultType] = DEFAULT,
        synonyms_set: Union[str, Sequence[str], DefaultType] = DEFAULT,
        tokenizer: Union[str, DefaultType] = DEFAULT,
        updateable: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if expand is not DEFAULT:
            kwargs["expand"] = expand
        if format is not DEFAULT:
            kwargs["format"] = format
        if lenient is not DEFAULT:
            kwargs["lenient"] = lenient
        if synonyms is not DEFAULT:
            kwargs["synonyms"] = synonyms
        if synonyms_path is not DEFAULT:
            kwargs["synonyms_path"] = synonyms_path
        if synonyms_set is not DEFAULT:
            kwargs["synonyms_set"] = synonyms_set
        if tokenizer is not DEFAULT:
            kwargs["tokenizer"] = tokenizer
        if updateable is not DEFAULT:
            kwargs["updateable"] = updateable
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class SynonymTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg expand: Expands definitions for equivalent synonym rules.
        Defaults to `true`.
    :arg format: Sets the synonym rules format.
    :arg lenient: If `true` ignores errors while parsing the synonym
        rules. It is important to note that only those synonym rules which
        cannot get parsed are ignored. Defaults to the value of the
        `updateable` setting.
    :arg synonyms: Used to define inline synonyms.
    :arg synonyms_path: Used to provide a synonym file. This path must be
        absolute or relative to the `config` location.
    :arg synonyms_set: Provide one or more synonym sets created through
        the Synonyms Management APIs. Maximum 100 sets per filter.
    :arg tokenizer: Controls the tokenizers that will be used to tokenize
        the synonym, this parameter is for backwards compatibility for
        indices that created before 6.0.
    :arg updateable: If `true` allows reloading search analyzers to pick
        up changes to synonym files. Only to be used for search analyzers.
        Defaults to `false`.
    :arg version:
    """

    type: Any
    expand: Union[bool, DefaultType]
    format: Union[Literal["solr", "wordnet"], DefaultType]
    lenient: Union[bool, DefaultType]
    synonyms: Union[Sequence[str], DefaultType]
    synonyms_path: Union[str, DefaultType]
    synonyms_set: Union[str, Sequence[str], DefaultType]
    tokenizer: Union[str, DefaultType]
    updateable: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        expand: Union[bool, DefaultType] = DEFAULT,
        format: Union[Literal["solr", "wordnet"], DefaultType] = DEFAULT,
        lenient: Union[bool, DefaultType] = DEFAULT,
        synonyms: Union[Sequence[str], DefaultType] = DEFAULT,
        synonyms_path: Union[str, DefaultType] = DEFAULT,
        synonyms_set: Union[str, Sequence[str], DefaultType] = DEFAULT,
        tokenizer: Union[str, DefaultType] = DEFAULT,
        updateable: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if expand is not DEFAULT:
            kwargs["expand"] = expand
        if format is not DEFAULT:
            kwargs["format"] = format
        if lenient is not DEFAULT:
            kwargs["lenient"] = lenient
        if synonyms is not DEFAULT:
            kwargs["synonyms"] = synonyms
        if synonyms_path is not DEFAULT:
            kwargs["synonyms_path"] = synonyms_path
        if synonyms_set is not DEFAULT:
            kwargs["synonyms_set"] = synonyms_set
        if tokenizer is not DEFAULT:
            kwargs["tokenizer"] = tokenizer
        if updateable is not DEFAULT:
            kwargs["updateable"] = updateable
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class TDigest(AttrDict[Any]):
    """
    :arg compression: Limits the maximum number of nodes used by the
        underlying TDigest algorithm to `20 * compression`, enabling
        control of memory usage and approximation error.
    :arg execution_hint: The default implementation of TDigest is
        optimized for performance, scaling to millions or even billions of
        sample values while maintaining acceptable accuracy levels (close
        to 1% relative error for millions of samples in some cases). To
        use an implementation optimized for accuracy, set this parameter
        to high_accuracy instead. Defaults to `default` if omitted.
    """

    compression: Union[int, DefaultType]
    execution_hint: Union[Literal["default", "high_accuracy"], DefaultType]

    def __init__(
        self,
        *,
        compression: Union[int, DefaultType] = DEFAULT,
        execution_hint: Union[
            Literal["default", "high_accuracy"], DefaultType
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if compression is not DEFAULT:
            kwargs["compression"] = compression
        if execution_hint is not DEFAULT:
            kwargs["execution_hint"] = execution_hint
        super().__init__(kwargs)


class TermQuery(AttrDict[Any]):
    """
    :arg value: (required) Term you wish to find in the provided field.
    :arg case_insensitive: Allows case insensitive matching of the value
        with the indexed field values when set to `true`. When `false`,
        the case sensitivity of matching depends on the underlying field’s
        mapping.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    value: Union[int, float, str, bool, None, DefaultType]
    case_insensitive: Union[bool, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        value: Union[int, float, str, bool, None, DefaultType] = DEFAULT,
        case_insensitive: Union[bool, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if value is not DEFAULT:
            kwargs["value"] = value
        if case_insensitive is not DEFAULT:
            kwargs["case_insensitive"] = case_insensitive
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class TermsLookup(AttrDict[Any]):
    """
    :arg index: (required)
    :arg id: (required)
    :arg path: (required)
    :arg routing:
    """

    index: Union[str, DefaultType]
    id: Union[str, DefaultType]
    path: Union[str, InstrumentedField, DefaultType]
    routing: Union[str, DefaultType]

    def __init__(
        self,
        *,
        index: Union[str, DefaultType] = DEFAULT,
        id: Union[str, DefaultType] = DEFAULT,
        path: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        routing: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if index is not DEFAULT:
            kwargs["index"] = index
        if id is not DEFAULT:
            kwargs["id"] = id
        if path is not DEFAULT:
            kwargs["path"] = str(path)
        if routing is not DEFAULT:
            kwargs["routing"] = routing
        super().__init__(kwargs)


class TermsPartition(AttrDict[Any]):
    """
    :arg num_partitions: (required) The number of partitions.
    :arg partition: (required) The partition number for this request.
    """

    num_partitions: Union[int, DefaultType]
    partition: Union[int, DefaultType]

    def __init__(
        self,
        *,
        num_partitions: Union[int, DefaultType] = DEFAULT,
        partition: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if num_partitions is not DEFAULT:
            kwargs["num_partitions"] = num_partitions
        if partition is not DEFAULT:
            kwargs["partition"] = partition
        super().__init__(kwargs)


class TermsSetQuery(AttrDict[Any]):
    """
    :arg terms: (required) Array of terms you wish to find in the provided
        field.
    :arg minimum_should_match: Specification describing number of matching
        terms required to return a document.
    :arg minimum_should_match_field: Numeric field containing the number
        of matching terms required to return a document.
    :arg minimum_should_match_script: Custom script containing the number
        of matching terms required to return a document.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    terms: Union[Sequence[Union[int, float, str, bool, None]], DefaultType]
    minimum_should_match: Union[int, str, DefaultType]
    minimum_should_match_field: Union[str, InstrumentedField, DefaultType]
    minimum_should_match_script: Union["Script", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        terms: Union[
            Sequence[Union[int, float, str, bool, None]], DefaultType
        ] = DEFAULT,
        minimum_should_match: Union[int, str, DefaultType] = DEFAULT,
        minimum_should_match_field: Union[
            str, InstrumentedField, DefaultType
        ] = DEFAULT,
        minimum_should_match_script: Union[
            "Script", Dict[str, Any], DefaultType
        ] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if terms is not DEFAULT:
            kwargs["terms"] = terms
        if minimum_should_match is not DEFAULT:
            kwargs["minimum_should_match"] = minimum_should_match
        if minimum_should_match_field is not DEFAULT:
            kwargs["minimum_should_match_field"] = str(minimum_should_match_field)
        if minimum_should_match_script is not DEFAULT:
            kwargs["minimum_should_match_script"] = minimum_should_match_script
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class TestPopulation(AttrDict[Any]):
    """
    :arg field: (required) The field to aggregate.
    :arg script:
    :arg filter: A filter used to define a set of records to run unpaired
        t-test on.
    """

    field: Union[str, InstrumentedField, DefaultType]
    script: Union["Script", Dict[str, Any], DefaultType]
    filter: Union[Query, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        filter: Union[Query, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if script is not DEFAULT:
            kwargs["script"] = script
        if filter is not DEFAULT:
            kwargs["filter"] = filter
        super().__init__(kwargs)


class TextEmbedding(AttrDict[Any]):
    """
    :arg model_text: (required) The text to be converted into a vector by
        the specified model
    :arg model_id: Model ID is required for all dense_vector fields but
        may be inferred for semantic_text fields
    """

    model_text: Union[str, DefaultType]
    model_id: Union[str, DefaultType]

    def __init__(
        self,
        *,
        model_text: Union[str, DefaultType] = DEFAULT,
        model_id: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if model_text is not DEFAULT:
            kwargs["model_text"] = model_text
        if model_id is not DEFAULT:
            kwargs["model_id"] = model_id
        super().__init__(kwargs)


class TextExpansionQuery(AttrDict[Any]):
    """
    :arg model_id: (required) The text expansion NLP model to use
    :arg model_text: (required) The query text
    :arg pruning_config: Token pruning configurations
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    model_id: Union[str, DefaultType]
    model_text: Union[str, DefaultType]
    pruning_config: Union["TokenPruningConfig", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        model_id: Union[str, DefaultType] = DEFAULT,
        model_text: Union[str, DefaultType] = DEFAULT,
        pruning_config: Union[
            "TokenPruningConfig", Dict[str, Any], DefaultType
        ] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if model_id is not DEFAULT:
            kwargs["model_id"] = model_id
        if model_text is not DEFAULT:
            kwargs["model_text"] = model_text
        if pruning_config is not DEFAULT:
            kwargs["pruning_config"] = pruning_config
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class TextIndexPrefixes(AttrDict[Any]):
    """
    :arg max_chars:
    :arg min_chars:
    """

    max_chars: Union[int, DefaultType]
    min_chars: Union[int, DefaultType]

    def __init__(
        self,
        *,
        max_chars: Union[int, DefaultType] = DEFAULT,
        min_chars: Union[int, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if max_chars is not DEFAULT:
            kwargs["max_chars"] = max_chars
        if min_chars is not DEFAULT:
            kwargs["min_chars"] = min_chars
        super().__init__(kwargs)


class ThaiTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class TokenPruningConfig(AttrDict[Any]):
    """
    :arg tokens_freq_ratio_threshold: Tokens whose frequency is more than
        this threshold times the average frequency of all tokens in the
        specified field are considered outliers and pruned. Defaults to
        `5` if omitted.
    :arg tokens_weight_threshold: Tokens whose weight is less than this
        threshold are considered nonsignificant and pruned. Defaults to
        `0.4` if omitted.
    :arg only_score_pruned_tokens: Whether to only score pruned tokens, vs
        only scoring kept tokens.
    """

    tokens_freq_ratio_threshold: Union[int, DefaultType]
    tokens_weight_threshold: Union[float, DefaultType]
    only_score_pruned_tokens: Union[bool, DefaultType]

    def __init__(
        self,
        *,
        tokens_freq_ratio_threshold: Union[int, DefaultType] = DEFAULT,
        tokens_weight_threshold: Union[float, DefaultType] = DEFAULT,
        only_score_pruned_tokens: Union[bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if tokens_freq_ratio_threshold is not DEFAULT:
            kwargs["tokens_freq_ratio_threshold"] = tokens_freq_ratio_threshold
        if tokens_weight_threshold is not DEFAULT:
            kwargs["tokens_weight_threshold"] = tokens_weight_threshold
        if only_score_pruned_tokens is not DEFAULT:
            kwargs["only_score_pruned_tokens"] = only_score_pruned_tokens
        super().__init__(kwargs)


class TopLeftBottomRightGeoBounds(AttrDict[Any]):
    """
    :arg top_left: (required)
    :arg bottom_right: (required)
    """

    top_left: Union[
        "LatLonGeoLocation",
        "GeoHashLocation",
        Sequence[float],
        str,
        Dict[str, Any],
        DefaultType,
    ]
    bottom_right: Union[
        "LatLonGeoLocation",
        "GeoHashLocation",
        Sequence[float],
        str,
        Dict[str, Any],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        top_left: Union[
            "LatLonGeoLocation",
            "GeoHashLocation",
            Sequence[float],
            str,
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        bottom_right: Union[
            "LatLonGeoLocation",
            "GeoHashLocation",
            Sequence[float],
            str,
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if top_left is not DEFAULT:
            kwargs["top_left"] = top_left
        if bottom_right is not DEFAULT:
            kwargs["bottom_right"] = bottom_right
        super().__init__(kwargs)


class TopMetricsValue(AttrDict[Any]):
    """
    :arg field: (required) A field to return as a metric.
    :arg missing: The value to treat a document as having when it has no
        value for the field. By default, a document that is missing any of
        the metrics or the sort value is ignored.
    """

    field: Union[str, InstrumentedField, DefaultType]
    missing: Union[str, int, float, bool, DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        missing: Union[str, int, float, bool, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if missing is not DEFAULT:
            kwargs["missing"] = missing
        super().__init__(kwargs)


class TopRightBottomLeftGeoBounds(AttrDict[Any]):
    """
    :arg top_right: (required)
    :arg bottom_left: (required)
    """

    top_right: Union[
        "LatLonGeoLocation",
        "GeoHashLocation",
        Sequence[float],
        str,
        Dict[str, Any],
        DefaultType,
    ]
    bottom_left: Union[
        "LatLonGeoLocation",
        "GeoHashLocation",
        Sequence[float],
        str,
        Dict[str, Any],
        DefaultType,
    ]

    def __init__(
        self,
        *,
        top_right: Union[
            "LatLonGeoLocation",
            "GeoHashLocation",
            Sequence[float],
            str,
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        bottom_left: Union[
            "LatLonGeoLocation",
            "GeoHashLocation",
            Sequence[float],
            str,
            Dict[str, Any],
            DefaultType,
        ] = DEFAULT,
        **kwargs: Any,
    ):
        if top_right is not DEFAULT:
            kwargs["top_right"] = top_right
        if bottom_left is not DEFAULT:
            kwargs["bottom_left"] = bottom_left
        super().__init__(kwargs)


class TrimTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class TruncateTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg length: Character limit for each token. Tokens exceeding this
        limit are truncated. Defaults to `10`.
    :arg version:
    """

    type: Any
    length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if length is not DEFAULT:
            kwargs["length"] = length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class UaxEmailUrlTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_token_length:
    :arg version:
    """

    type: Any
    max_token_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_token_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_token_length is not DEFAULT:
            kwargs["max_token_length"] = max_token_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class UniqueTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg only_on_same_position: If `true`, only remove duplicate tokens in
        the same position. Defaults to `false`.
    :arg version:
    """

    type: Any
    only_on_same_position: Union[bool, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        only_on_same_position: Union[bool, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if only_on_same_position is not DEFAULT:
            kwargs["only_on_same_position"] = only_on_same_position
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class UppercaseTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg version:
    """

    type: Any
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class WeightedAverageValue(AttrDict[Any]):
    """
    :arg field: The field from which to extract the values or weights.
    :arg missing: A value or weight to use if the field is missing.
    :arg script:
    """

    field: Union[str, InstrumentedField, DefaultType]
    missing: Union[float, DefaultType]
    script: Union["Script", Dict[str, Any], DefaultType]

    def __init__(
        self,
        *,
        field: Union[str, InstrumentedField, DefaultType] = DEFAULT,
        missing: Union[float, DefaultType] = DEFAULT,
        script: Union["Script", Dict[str, Any], DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if field is not DEFAULT:
            kwargs["field"] = str(field)
        if missing is not DEFAULT:
            kwargs["missing"] = missing
        if script is not DEFAULT:
            kwargs["script"] = script
        super().__init__(kwargs)


class WeightedTokensQuery(AttrDict[Any]):
    """
    :arg tokens: (required) The tokens representing this query
    :arg pruning_config: Token pruning configurations
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    tokens: Union[Mapping[str, float], Sequence[Mapping[str, float]], DefaultType]
    pruning_config: Union["TokenPruningConfig", Dict[str, Any], DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        tokens: Union[
            Mapping[str, float], Sequence[Mapping[str, float]], DefaultType
        ] = DEFAULT,
        pruning_config: Union[
            "TokenPruningConfig", Dict[str, Any], DefaultType
        ] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if tokens is not DEFAULT:
            kwargs["tokens"] = tokens
        if pruning_config is not DEFAULT:
            kwargs["pruning_config"] = pruning_config
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class WhitespaceTokenizer(AttrDict[Any]):
    """
    :arg type: (required)
    :arg max_token_length:
    :arg version:
    """

    type: Any
    max_token_length: Union[int, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        max_token_length: Union[int, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if max_token_length is not DEFAULT:
            kwargs["max_token_length"] = max_token_length
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class WildcardQuery(AttrDict[Any]):
    """
    :arg case_insensitive: Allows case insensitive matching of the pattern
        with the indexed field values when set to true. Default is false
        which means the case sensitivity of matching depends on the
        underlying field’s mapping.
    :arg rewrite: Method used to rewrite the query.
    :arg value: Wildcard pattern for terms you wish to find in the
        provided field. Required, when wildcard is not set.
    :arg wildcard: Wildcard pattern for terms you wish to find in the
        provided field. Required, when value is not set.
    :arg boost: Floating point number used to decrease or increase the
        relevance scores of the query. Boost values are relative to the
        default value of 1.0. A boost value between 0 and 1.0 decreases
        the relevance score. A value greater than 1.0 increases the
        relevance score. Defaults to `1` if omitted.
    :arg _name:
    """

    case_insensitive: Union[bool, DefaultType]
    rewrite: Union[str, DefaultType]
    value: Union[str, DefaultType]
    wildcard: Union[str, DefaultType]
    boost: Union[float, DefaultType]
    _name: Union[str, DefaultType]

    def __init__(
        self,
        *,
        case_insensitive: Union[bool, DefaultType] = DEFAULT,
        rewrite: Union[str, DefaultType] = DEFAULT,
        value: Union[str, DefaultType] = DEFAULT,
        wildcard: Union[str, DefaultType] = DEFAULT,
        boost: Union[float, DefaultType] = DEFAULT,
        _name: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if case_insensitive is not DEFAULT:
            kwargs["case_insensitive"] = case_insensitive
        if rewrite is not DEFAULT:
            kwargs["rewrite"] = rewrite
        if value is not DEFAULT:
            kwargs["value"] = value
        if wildcard is not DEFAULT:
            kwargs["wildcard"] = wildcard
        if boost is not DEFAULT:
            kwargs["boost"] = boost
        if _name is not DEFAULT:
            kwargs["_name"] = _name
        super().__init__(kwargs)


class WktGeoBounds(AttrDict[Any]):
    """
    :arg wkt: (required)
    """

    wkt: Union[str, DefaultType]

    def __init__(self, *, wkt: Union[str, DefaultType] = DEFAULT, **kwargs: Any):
        if wkt is not DEFAULT:
            kwargs["wkt"] = wkt
        super().__init__(kwargs)


class WordDelimiterGraphTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg adjust_offsets: If `true`, the filter adjusts the offsets of
        split or catenated tokens to better reflect their actual position
        in the token stream. Defaults to `true`.
    :arg ignore_keywords: If `true`, the filter skips tokens with a
        keyword attribute of true. Defaults to `false`.
    :arg catenate_all: If `true`, the filter produces catenated tokens for
        chains of alphanumeric characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg catenate_numbers: If `true`, the filter produces catenated tokens
        for chains of numeric characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg catenate_words: If `true`, the filter produces catenated tokens
        for chains of alphabetical characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg generate_number_parts: If `true`, the filter includes tokens
        consisting of only numeric characters in the output. If `false`,
        the filter excludes these tokens from the output. Defaults to
        `true`.
    :arg generate_word_parts: If `true`, the filter includes tokens
        consisting of only alphabetical characters in the output. If
        `false`, the filter excludes these tokens from the output.
        Defaults to `true`.
    :arg preserve_original: If `true`, the filter includes the original
        version of any split tokens in the output. This original version
        includes non-alphanumeric delimiters. Defaults to `false`.
    :arg protected_words: Array of tokens the filter won’t split.
    :arg protected_words_path: Path to a file that contains a list of
        tokens the filter won’t split. This path must be absolute or
        relative to the `config` location, and the file must be UTF-8
        encoded. Each token in the file must be separated by a line break.
    :arg split_on_case_change: If `true`, the filter splits tokens at
        letter case transitions. For example: camelCase -> [ camel, Case
        ]. Defaults to `true`.
    :arg split_on_numerics: If `true`, the filter splits tokens at letter-
        number transitions. For example: j2se -> [ j, 2, se ]. Defaults to
        `true`.
    :arg stem_english_possessive: If `true`, the filter removes the
        English possessive (`'s`) from the end of each token. For example:
        O'Neil's -> [ O, Neil ]. Defaults to `true`.
    :arg type_table: Array of custom type mappings for characters. This
        allows you to map non-alphanumeric characters as numeric or
        alphanumeric to avoid splitting on those characters.
    :arg type_table_path: Path to a file that contains custom type
        mappings for characters. This allows you to map non-alphanumeric
        characters as numeric or alphanumeric to avoid splitting on those
        characters.
    :arg version:
    """

    type: Any
    adjust_offsets: Union[bool, DefaultType]
    ignore_keywords: Union[bool, DefaultType]
    catenate_all: Union[bool, DefaultType]
    catenate_numbers: Union[bool, DefaultType]
    catenate_words: Union[bool, DefaultType]
    generate_number_parts: Union[bool, DefaultType]
    generate_word_parts: Union[bool, DefaultType]
    preserve_original: Any
    protected_words: Union[Sequence[str], DefaultType]
    protected_words_path: Union[str, DefaultType]
    split_on_case_change: Union[bool, DefaultType]
    split_on_numerics: Union[bool, DefaultType]
    stem_english_possessive: Union[bool, DefaultType]
    type_table: Union[Sequence[str], DefaultType]
    type_table_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        adjust_offsets: Union[bool, DefaultType] = DEFAULT,
        ignore_keywords: Union[bool, DefaultType] = DEFAULT,
        catenate_all: Union[bool, DefaultType] = DEFAULT,
        catenate_numbers: Union[bool, DefaultType] = DEFAULT,
        catenate_words: Union[bool, DefaultType] = DEFAULT,
        generate_number_parts: Union[bool, DefaultType] = DEFAULT,
        generate_word_parts: Union[bool, DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        protected_words: Union[Sequence[str], DefaultType] = DEFAULT,
        protected_words_path: Union[str, DefaultType] = DEFAULT,
        split_on_case_change: Union[bool, DefaultType] = DEFAULT,
        split_on_numerics: Union[bool, DefaultType] = DEFAULT,
        stem_english_possessive: Union[bool, DefaultType] = DEFAULT,
        type_table: Union[Sequence[str], DefaultType] = DEFAULT,
        type_table_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if adjust_offsets is not DEFAULT:
            kwargs["adjust_offsets"] = adjust_offsets
        if ignore_keywords is not DEFAULT:
            kwargs["ignore_keywords"] = ignore_keywords
        if catenate_all is not DEFAULT:
            kwargs["catenate_all"] = catenate_all
        if catenate_numbers is not DEFAULT:
            kwargs["catenate_numbers"] = catenate_numbers
        if catenate_words is not DEFAULT:
            kwargs["catenate_words"] = catenate_words
        if generate_number_parts is not DEFAULT:
            kwargs["generate_number_parts"] = generate_number_parts
        if generate_word_parts is not DEFAULT:
            kwargs["generate_word_parts"] = generate_word_parts
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if protected_words is not DEFAULT:
            kwargs["protected_words"] = protected_words
        if protected_words_path is not DEFAULT:
            kwargs["protected_words_path"] = protected_words_path
        if split_on_case_change is not DEFAULT:
            kwargs["split_on_case_change"] = split_on_case_change
        if split_on_numerics is not DEFAULT:
            kwargs["split_on_numerics"] = split_on_numerics
        if stem_english_possessive is not DEFAULT:
            kwargs["stem_english_possessive"] = stem_english_possessive
        if type_table is not DEFAULT:
            kwargs["type_table"] = type_table
        if type_table_path is not DEFAULT:
            kwargs["type_table_path"] = type_table_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class WordDelimiterTokenFilter(AttrDict[Any]):
    """
    :arg type: (required)
    :arg catenate_all: If `true`, the filter produces catenated tokens for
        chains of alphanumeric characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg catenate_numbers: If `true`, the filter produces catenated tokens
        for chains of numeric characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg catenate_words: If `true`, the filter produces catenated tokens
        for chains of alphabetical characters separated by non-alphabetic
        delimiters. Defaults to `false`.
    :arg generate_number_parts: If `true`, the filter includes tokens
        consisting of only numeric characters in the output. If `false`,
        the filter excludes these tokens from the output. Defaults to
        `true`.
    :arg generate_word_parts: If `true`, the filter includes tokens
        consisting of only alphabetical characters in the output. If
        `false`, the filter excludes these tokens from the output.
        Defaults to `true`.
    :arg preserve_original: If `true`, the filter includes the original
        version of any split tokens in the output. This original version
        includes non-alphanumeric delimiters. Defaults to `false`.
    :arg protected_words: Array of tokens the filter won’t split.
    :arg protected_words_path: Path to a file that contains a list of
        tokens the filter won’t split. This path must be absolute or
        relative to the `config` location, and the file must be UTF-8
        encoded. Each token in the file must be separated by a line break.
    :arg split_on_case_change: If `true`, the filter splits tokens at
        letter case transitions. For example: camelCase -> [ camel, Case
        ]. Defaults to `true`.
    :arg split_on_numerics: If `true`, the filter splits tokens at letter-
        number transitions. For example: j2se -> [ j, 2, se ]. Defaults to
        `true`.
    :arg stem_english_possessive: If `true`, the filter removes the
        English possessive (`'s`) from the end of each token. For example:
        O'Neil's -> [ O, Neil ]. Defaults to `true`.
    :arg type_table: Array of custom type mappings for characters. This
        allows you to map non-alphanumeric characters as numeric or
        alphanumeric to avoid splitting on those characters.
    :arg type_table_path: Path to a file that contains custom type
        mappings for characters. This allows you to map non-alphanumeric
        characters as numeric or alphanumeric to avoid splitting on those
        characters.
    :arg version:
    """

    type: Any
    catenate_all: Union[bool, DefaultType]
    catenate_numbers: Union[bool, DefaultType]
    catenate_words: Union[bool, DefaultType]
    generate_number_parts: Union[bool, DefaultType]
    generate_word_parts: Union[bool, DefaultType]
    preserve_original: Any
    protected_words: Union[Sequence[str], DefaultType]
    protected_words_path: Union[str, DefaultType]
    split_on_case_change: Union[bool, DefaultType]
    split_on_numerics: Union[bool, DefaultType]
    stem_english_possessive: Union[bool, DefaultType]
    type_table: Union[Sequence[str], DefaultType]
    type_table_path: Union[str, DefaultType]
    version: Union[str, DefaultType]

    def __init__(
        self,
        *,
        type: Any = DEFAULT,
        catenate_all: Union[bool, DefaultType] = DEFAULT,
        catenate_numbers: Union[bool, DefaultType] = DEFAULT,
        catenate_words: Union[bool, DefaultType] = DEFAULT,
        generate_number_parts: Union[bool, DefaultType] = DEFAULT,
        generate_word_parts: Union[bool, DefaultType] = DEFAULT,
        preserve_original: Any = DEFAULT,
        protected_words: Union[Sequence[str], DefaultType] = DEFAULT,
        protected_words_path: Union[str, DefaultType] = DEFAULT,
        split_on_case_change: Union[bool, DefaultType] = DEFAULT,
        split_on_numerics: Union[bool, DefaultType] = DEFAULT,
        stem_english_possessive: Union[bool, DefaultType] = DEFAULT,
        type_table: Union[Sequence[str], DefaultType] = DEFAULT,
        type_table_path: Union[str, DefaultType] = DEFAULT,
        version: Union[str, DefaultType] = DEFAULT,
        **kwargs: Any,
    ):
        if type is not DEFAULT:
            kwargs["type"] = type
        if catenate_all is not DEFAULT:
            kwargs["catenate_all"] = catenate_all
        if catenate_numbers is not DEFAULT:
            kwargs["catenate_numbers"] = catenate_numbers
        if catenate_words is not DEFAULT:
            kwargs["catenate_words"] = catenate_words
        if generate_number_parts is not DEFAULT:
            kwargs["generate_number_parts"] = generate_number_parts
        if generate_word_parts is not DEFAULT:
            kwargs["generate_word_parts"] = generate_word_parts
        if preserve_original is not DEFAULT:
            kwargs["preserve_original"] = preserve_original
        if protected_words is not DEFAULT:
            kwargs["protected_words"] = protected_words
        if protected_words_path is not DEFAULT:
            kwargs["protected_words_path"] = protected_words_path
        if split_on_case_change is not DEFAULT:
            kwargs["split_on_case_change"] = split_on_case_change
        if split_on_numerics is not DEFAULT:
            kwargs["split_on_numerics"] = split_on_numerics
        if stem_english_possessive is not DEFAULT:
            kwargs["stem_english_possessive"] = stem_english_possessive
        if type_table is not DEFAULT:
            kwargs["type_table"] = type_table
        if type_table_path is not DEFAULT:
            kwargs["type_table_path"] = type_table_path
        if version is not DEFAULT:
            kwargs["version"] = version
        super().__init__(kwargs)


class AdjacencyMatrixAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["AdjacencyMatrixBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "AdjacencyMatrixBucket"]:
        return self.buckets  # type: ignore[return-value]


class AdjacencyMatrixBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: str
    doc_count: int


class AggregationBreakdown(AttrDict[Any]):
    """
    :arg build_aggregation: (required)
    :arg build_aggregation_count: (required)
    :arg build_leaf_collector: (required)
    :arg build_leaf_collector_count: (required)
    :arg collect: (required)
    :arg collect_count: (required)
    :arg initialize: (required)
    :arg initialize_count: (required)
    :arg reduce: (required)
    :arg reduce_count: (required)
    :arg post_collection:
    :arg post_collection_count:
    """

    build_aggregation: int
    build_aggregation_count: int
    build_leaf_collector: int
    build_leaf_collector_count: int
    collect: int
    collect_count: int
    initialize: int
    initialize_count: int
    reduce: int
    reduce_count: int
    post_collection: int
    post_collection_count: int


class AggregationProfile(AttrDict[Any]):
    """
    :arg breakdown: (required)
    :arg description: (required)
    :arg time_in_nanos: (required)
    :arg type: (required)
    :arg debug:
    :arg children:
    """

    breakdown: "AggregationBreakdown"
    description: str
    time_in_nanos: Any
    type: str
    debug: "AggregationProfileDebug"
    children: Sequence["AggregationProfile"]


class AggregationProfileDebug(AttrDict[Any]):
    """
    :arg segments_with_multi_valued_ords:
    :arg collection_strategy:
    :arg segments_with_single_valued_ords:
    :arg total_buckets:
    :arg built_buckets:
    :arg result_strategy:
    :arg has_filter:
    :arg delegate:
    :arg delegate_debug:
    :arg chars_fetched:
    :arg extract_count:
    :arg extract_ns:
    :arg values_fetched:
    :arg collect_analyzed_ns:
    :arg collect_analyzed_count:
    :arg surviving_buckets:
    :arg ordinals_collectors_used:
    :arg ordinals_collectors_overhead_too_high:
    :arg string_hashing_collectors_used:
    :arg numeric_collectors_used:
    :arg empty_collectors_used:
    :arg deferred_aggregators:
    :arg segments_with_doc_count_field:
    :arg segments_with_deleted_docs:
    :arg filters:
    :arg segments_counted:
    :arg segments_collected:
    :arg map_reducer:
    :arg brute_force_used:
    :arg dynamic_pruning_attempted:
    :arg dynamic_pruning_used:
    :arg skipped_due_to_no_data:
    """

    segments_with_multi_valued_ords: int
    collection_strategy: str
    segments_with_single_valued_ords: int
    total_buckets: int
    built_buckets: int
    result_strategy: str
    has_filter: bool
    delegate: str
    delegate_debug: "AggregationProfileDebug"
    chars_fetched: int
    extract_count: int
    extract_ns: int
    values_fetched: int
    collect_analyzed_ns: int
    collect_analyzed_count: int
    surviving_buckets: int
    ordinals_collectors_used: int
    ordinals_collectors_overhead_too_high: int
    string_hashing_collectors_used: int
    numeric_collectors_used: int
    empty_collectors_used: int
    deferred_aggregators: Sequence[str]
    segments_with_doc_count_field: int
    segments_with_deleted_docs: int
    filters: Sequence["AggregationProfileDelegateDebugFilter"]
    segments_counted: int
    segments_collected: int
    map_reducer: str
    brute_force_used: int
    dynamic_pruning_attempted: int
    dynamic_pruning_used: int
    skipped_due_to_no_data: int


class AggregationProfileDelegateDebugFilter(AttrDict[Any]):
    """
    :arg results_from_metadata:
    :arg query:
    :arg specialized_for:
    :arg segments_counted_in_constant_time:
    """

    results_from_metadata: int
    query: str
    specialized_for: str
    segments_counted_in_constant_time: int


class ArrayPercentilesItem(AttrDict[Any]):
    """
    :arg key: (required)
    :arg value: (required)
    :arg value_as_string:
    """

    key: float
    value: Union[float, None]
    value_as_string: str


class AutoDateHistogramAggregate(AttrDict[Any]):
    """
    :arg interval: (required)
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    interval: str
    buckets: Sequence["DateHistogramBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "DateHistogramBucket"]:
        return self.buckets  # type: ignore[return-value]


class AvgAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class BoxPlotAggregate(AttrDict[Any]):
    """
    :arg min: (required)
    :arg max: (required)
    :arg q1: (required)
    :arg q2: (required)
    :arg q3: (required)
    :arg lower: (required)
    :arg upper: (required)
    :arg min_as_string:
    :arg max_as_string:
    :arg q1_as_string:
    :arg q2_as_string:
    :arg q3_as_string:
    :arg lower_as_string:
    :arg upper_as_string:
    :arg meta:
    """

    min: float
    max: float
    q1: float
    q2: float
    q3: float
    lower: float
    upper: float
    min_as_string: str
    max_as_string: str
    q1_as_string: str
    q2_as_string: str
    q3_as_string: str
    lower_as_string: str
    upper_as_string: str
    meta: Mapping[str, Any]


class BucketMetricValueAggregate(AttrDict[Any]):
    """
    :arg keys: (required)
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    keys: Sequence[str]  # type: ignore[assignment]
    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class BulkIndexByScrollFailure(AttrDict[Any]):
    """
    :arg cause: (required)
    :arg id: (required)
    :arg index: (required)
    :arg status: (required)
    """

    cause: "ErrorCause"
    id: str
    index: str
    status: int


class CardinalityAggregate(AttrDict[Any]):
    """
    :arg value: (required)
    :arg meta:
    """

    value: int
    meta: Mapping[str, Any]


class CartesianBoundsAggregate(AttrDict[Any]):
    """
    :arg bounds:
    :arg meta:
    """

    bounds: "TopLeftBottomRightGeoBounds"
    meta: Mapping[str, Any]


class CartesianCentroidAggregate(AttrDict[Any]):
    """
    :arg count: (required)
    :arg location:
    :arg meta:
    """

    count: int
    location: "CartesianPoint"
    meta: Mapping[str, Any]


class CartesianPoint(AttrDict[Any]):
    """
    :arg x: (required)
    :arg y: (required)
    """

    x: float
    y: float


class ChangePointAggregate(AttrDict[Any]):
    """
    :arg type: (required)
    :arg bucket:
    :arg meta:
    """

    type: "ChangeType"
    bucket: "ChangePointBucket"
    meta: Mapping[str, Any]


class ChangePointBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: Union[int, float, str, bool, None]
    doc_count: int


class ChangeType(AttrDict[Any]):
    """
    :arg dip:
    :arg distribution_change:
    :arg indeterminable:
    :arg non_stationary:
    :arg spike:
    :arg stationary:
    :arg step_change:
    :arg trend_change:
    """

    dip: "Dip"
    distribution_change: "DistributionChange"
    indeterminable: "Indeterminable"
    non_stationary: "NonStationary"
    spike: "Spike"
    stationary: "Stationary"
    step_change: "StepChange"
    trend_change: "TrendChange"


class ChildrenAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class ClusterDetails(AttrDict[Any]):
    """
    :arg status: (required)
    :arg indices: (required)
    :arg timed_out: (required)
    :arg took:
    :arg _shards:
    :arg failures:
    """

    status: Literal["running", "successful", "partial", "skipped", "failed"]
    indices: str
    timed_out: bool
    took: Any
    _shards: "ShardStatistics"
    failures: Sequence["ShardFailure"]


class ClusterStatistics(AttrDict[Any]):
    """
    :arg skipped: (required)
    :arg successful: (required)
    :arg total: (required)
    :arg running: (required)
    :arg partial: (required)
    :arg failed: (required)
    :arg details:
    """

    skipped: int
    successful: int
    total: int
    running: int
    partial: int
    failed: int
    details: Mapping[str, "ClusterDetails"]


class Collector(AttrDict[Any]):
    """
    :arg name: (required)
    :arg reason: (required)
    :arg time_in_nanos: (required)
    :arg children:
    """

    name: str
    reason: str
    time_in_nanos: Any
    children: Sequence["Collector"]


class CompletionSuggest(AttrDict[Any]):
    """
    :arg options: (required)
    :arg length: (required)
    :arg offset: (required)
    :arg text: (required)
    """

    options: Sequence["CompletionSuggestOption"]
    length: int
    offset: int
    text: str


class CompletionSuggestOption(AttrDict[Any]):
    """
    :arg text: (required)
    :arg collate_match:
    :arg contexts:
    :arg fields:
    :arg _id:
    :arg _index:
    :arg _routing:
    :arg _score:
    :arg _source:
    :arg score:
    """

    text: str
    collate_match: bool
    contexts: Mapping[
        str,
        Sequence[
            Union[
                str, Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]
            ]
        ],
    ]
    fields: Mapping[str, Any]
    _id: str
    _index: str
    _routing: str
    _score: float
    _source: Any
    score: float


class CompositeAggregate(AttrDict[Any]):
    """
    :arg after_key:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    after_key: Mapping[str, Union[int, float, str, bool, None]]
    buckets: Sequence["CompositeBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "CompositeBucket"]:
        return self.buckets  # type: ignore[return-value]


class CompositeBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: Mapping[str, Union[int, float, str, bool, None]]
    doc_count: int


class CumulativeCardinalityAggregate(AttrDict[Any]):
    """
    Result of the `cumulative_cardinality` aggregation

    :arg value: (required)
    :arg value_as_string:
    :arg meta:
    """

    value: int
    value_as_string: str
    meta: Mapping[str, Any]


class DateHistogramAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["DateHistogramBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "DateHistogramBucket"]:
        return self.buckets  # type: ignore[return-value]


class DateHistogramBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    """

    key: Any
    doc_count: int
    key_as_string: str


class DateRangeAggregate(AttrDict[Any]):
    """
    Result of a `date_range` aggregation. Same format as a for a `range`
    aggregation: `from` and `to` in `buckets` are milliseconds since the
    Epoch, represented as a floating point number.

    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["RangeBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "RangeBucket"]:
        return self.buckets  # type: ignore[return-value]


class DerivativeAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg normalized_value:
    :arg normalized_value_as_string:
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    normalized_value: float
    normalized_value_as_string: str
    value_as_string: str
    meta: Mapping[str, Any]


class DfsKnnProfile(AttrDict[Any]):
    """
    :arg query: (required)
    :arg rewrite_time: (required)
    :arg collector: (required)
    :arg vector_operations_count:
    """

    query: Sequence["KnnQueryProfileResult"]
    rewrite_time: int
    collector: Sequence["KnnCollectorResult"]
    vector_operations_count: int


class DfsProfile(AttrDict[Any]):
    """
    :arg statistics:
    :arg knn:
    """

    statistics: "DfsStatisticsProfile"
    knn: Sequence["DfsKnnProfile"]


class DfsStatisticsBreakdown(AttrDict[Any]):
    """
    :arg collection_statistics: (required)
    :arg collection_statistics_count: (required)
    :arg create_weight: (required)
    :arg create_weight_count: (required)
    :arg rewrite: (required)
    :arg rewrite_count: (required)
    :arg term_statistics: (required)
    :arg term_statistics_count: (required)
    """

    collection_statistics: int
    collection_statistics_count: int
    create_weight: int
    create_weight_count: int
    rewrite: int
    rewrite_count: int
    term_statistics: int
    term_statistics_count: int


class DfsStatisticsProfile(AttrDict[Any]):
    """
    :arg type: (required)
    :arg description: (required)
    :arg time_in_nanos: (required)
    :arg breakdown: (required)
    :arg time:
    :arg debug:
    :arg children:
    """

    type: str
    description: str
    time_in_nanos: Any
    breakdown: "DfsStatisticsBreakdown"
    time: Any
    debug: Mapping[str, Any]
    children: Sequence["DfsStatisticsProfile"]


class Dip(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg change_point: (required)
    """

    p_value: float
    change_point: int


class DistributionChange(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg change_point: (required)
    """

    p_value: float
    change_point: int


class DoubleTermsAggregate(AttrDict[Any]):
    """
    Result of a `terms` aggregation when the field is some kind of decimal
    number like a float, double, or distance.

    :arg doc_count_error_upper_bound:
    :arg sum_other_doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    doc_count_error_upper_bound: int
    sum_other_doc_count: int
    buckets: Sequence["DoubleTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "DoubleTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class DoubleTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    :arg doc_count_error_upper_bound:
    """

    key: float
    doc_count: int
    key_as_string: str
    doc_count_error_upper_bound: int


class ErrorCause(AttrDict[Any]):
    """
    Cause and details about a request failure. This class defines the
    properties common to all error types. Additional details are also
    provided, that depend on the error type.

    :arg type: (required) The type of error
    :arg reason: A human-readable explanation of the error, in English.
    :arg stack_trace: The server stack trace. Present only if the
        `error_trace=true` parameter was sent with the request.
    :arg caused_by:
    :arg root_cause:
    :arg suppressed:
    """

    type: str
    reason: Union[str, None]
    stack_trace: str
    caused_by: "ErrorCause"
    root_cause: Sequence["ErrorCause"]
    suppressed: Sequence["ErrorCause"]


class Explanation(AttrDict[Any]):
    """
    :arg description: (required)
    :arg details: (required)
    :arg value: (required)
    """

    description: str
    details: Sequence["ExplanationDetail"]
    value: float


class ExplanationDetail(AttrDict[Any]):
    """
    :arg description: (required)
    :arg value: (required)
    :arg details:
    """

    description: str
    value: float
    details: Sequence["ExplanationDetail"]


class ExtendedStatsAggregate(AttrDict[Any]):
    """
    :arg sum_of_squares: (required)
    :arg variance: (required)
    :arg variance_population: (required)
    :arg variance_sampling: (required)
    :arg std_deviation: (required)
    :arg std_deviation_population: (required)
    :arg std_deviation_sampling: (required)
    :arg count: (required)
    :arg min: (required)
    :arg max: (required)
    :arg avg: (required)
    :arg sum: (required)
    :arg std_deviation_bounds:
    :arg sum_of_squares_as_string:
    :arg variance_as_string:
    :arg variance_population_as_string:
    :arg variance_sampling_as_string:
    :arg std_deviation_as_string:
    :arg std_deviation_bounds_as_string:
    :arg min_as_string:
    :arg max_as_string:
    :arg avg_as_string:
    :arg sum_as_string:
    :arg meta:
    """

    sum_of_squares: Union[float, None]
    variance: Union[float, None]
    variance_population: Union[float, None]
    variance_sampling: Union[float, None]
    std_deviation: Union[float, None]
    std_deviation_population: Union[float, None]
    std_deviation_sampling: Union[float, None]
    count: int
    min: Union[float, None]
    max: Union[float, None]
    avg: Union[float, None]
    sum: float
    std_deviation_bounds: "StandardDeviationBounds"
    sum_of_squares_as_string: str
    variance_as_string: str
    variance_population_as_string: str
    variance_sampling_as_string: str
    std_deviation_as_string: str
    std_deviation_bounds_as_string: "StandardDeviationBoundsAsString"
    min_as_string: str
    max_as_string: str
    avg_as_string: str
    sum_as_string: str
    meta: Mapping[str, Any]


class ExtendedStatsBucketAggregate(AttrDict[Any]):
    """
    :arg sum_of_squares: (required)
    :arg variance: (required)
    :arg variance_population: (required)
    :arg variance_sampling: (required)
    :arg std_deviation: (required)
    :arg std_deviation_population: (required)
    :arg std_deviation_sampling: (required)
    :arg count: (required)
    :arg min: (required)
    :arg max: (required)
    :arg avg: (required)
    :arg sum: (required)
    :arg std_deviation_bounds:
    :arg sum_of_squares_as_string:
    :arg variance_as_string:
    :arg variance_population_as_string:
    :arg variance_sampling_as_string:
    :arg std_deviation_as_string:
    :arg std_deviation_bounds_as_string:
    :arg min_as_string:
    :arg max_as_string:
    :arg avg_as_string:
    :arg sum_as_string:
    :arg meta:
    """

    sum_of_squares: Union[float, None]
    variance: Union[float, None]
    variance_population: Union[float, None]
    variance_sampling: Union[float, None]
    std_deviation: Union[float, None]
    std_deviation_population: Union[float, None]
    std_deviation_sampling: Union[float, None]
    count: int
    min: Union[float, None]
    max: Union[float, None]
    avg: Union[float, None]
    sum: float
    std_deviation_bounds: "StandardDeviationBounds"
    sum_of_squares_as_string: str
    variance_as_string: str
    variance_population_as_string: str
    variance_sampling_as_string: str
    std_deviation_as_string: str
    std_deviation_bounds_as_string: "StandardDeviationBoundsAsString"
    min_as_string: str
    max_as_string: str
    avg_as_string: str
    sum_as_string: str
    meta: Mapping[str, Any]


class FetchProfile(AttrDict[Any]):
    """
    :arg type: (required)
    :arg description: (required)
    :arg time_in_nanos: (required)
    :arg breakdown: (required)
    :arg debug:
    :arg children:
    """

    type: str
    description: str
    time_in_nanos: Any
    breakdown: "FetchProfileBreakdown"
    debug: "FetchProfileDebug"
    children: Sequence["FetchProfile"]


class FetchProfileBreakdown(AttrDict[Any]):
    """
    :arg load_source:
    :arg load_source_count:
    :arg load_stored_fields:
    :arg load_stored_fields_count:
    :arg next_reader:
    :arg next_reader_count:
    :arg process_count:
    :arg process:
    """

    load_source: int
    load_source_count: int
    load_stored_fields: int
    load_stored_fields_count: int
    next_reader: int
    next_reader_count: int
    process_count: int
    process: int


class FetchProfileDebug(AttrDict[Any]):
    """
    :arg stored_fields:
    :arg fast_path:
    """

    stored_fields: Sequence[str]
    fast_path: int


class FilterAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class FiltersAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["FiltersBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "FiltersBucket"]:
        return self.buckets  # type: ignore[return-value]


class FiltersBucket(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg key:
    """

    doc_count: int
    key: str


class FrequentItemSetsAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["FrequentItemSetsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "FrequentItemSetsBucket"]:
        return self.buckets  # type: ignore[return-value]


class FrequentItemSetsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg support: (required)
    :arg doc_count: (required)
    """

    key: Mapping[str, Sequence[str]]
    support: float
    doc_count: int


class GeoBoundsAggregate(AttrDict[Any]):
    """
    :arg bounds:
    :arg meta:
    """

    bounds: Union[
        "CoordsGeoBounds",
        "TopLeftBottomRightGeoBounds",
        "TopRightBottomLeftGeoBounds",
        "WktGeoBounds",
    ]
    meta: Mapping[str, Any]


class GeoCentroidAggregate(AttrDict[Any]):
    """
    :arg count: (required)
    :arg location:
    :arg meta:
    """

    count: int
    location: Union["LatLonGeoLocation", "GeoHashLocation", Sequence[float], str]
    meta: Mapping[str, Any]


class GeoDistanceAggregate(AttrDict[Any]):
    """
    Result of a `geo_distance` aggregation. The unit for `from` and `to`
    is meters by default.

    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["RangeBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "RangeBucket"]:
        return self.buckets  # type: ignore[return-value]


class GeoHashGridAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["GeoHashGridBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "GeoHashGridBucket"]:
        return self.buckets  # type: ignore[return-value]


class GeoHashGridBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: str
    doc_count: int


class GeoHexGridAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["GeoHexGridBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "GeoHexGridBucket"]:
        return self.buckets  # type: ignore[return-value]


class GeoHexGridBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: str
    doc_count: int


class GeoLine(AttrDict[Any]):
    """
    A GeoJson GeoLine.

    :arg type: (required) Always `"LineString"`
    :arg coordinates: (required) Array of `[lon, lat]` coordinates
    """

    type: str
    coordinates: Sequence[Sequence[float]]


class GeoLineAggregate(AttrDict[Any]):
    """
    :arg type: (required)
    :arg geometry: (required)
    :arg properties: (required)
    :arg meta:
    """

    type: str
    geometry: "GeoLine"
    properties: Any
    meta: Mapping[str, Any]


class GeoTileGridAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["GeoTileGridBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "GeoTileGridBucket"]:
        return self.buckets  # type: ignore[return-value]


class GeoTileGridBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: str
    doc_count: int


class GlobalAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class HdrPercentileRanksAggregate(AttrDict[Any]):
    """
    :arg values: (required)
    :arg meta:
    """

    values: Union[
        Mapping[str, Union[str, float, None]], Sequence["ArrayPercentilesItem"]
    ]
    meta: Mapping[str, Any]


class HdrPercentilesAggregate(AttrDict[Any]):
    """
    :arg values: (required)
    :arg meta:
    """

    values: Union[
        Mapping[str, Union[str, float, None]], Sequence["ArrayPercentilesItem"]
    ]
    meta: Mapping[str, Any]


class HistogramAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["HistogramBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "HistogramBucket"]:
        return self.buckets  # type: ignore[return-value]


class HistogramBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    """

    key: float
    doc_count: int
    key_as_string: str


class Hit(AttrDict[Any]):
    """
    :arg index: (required)
    :arg id:
    :arg score:
    :arg explanation:
    :arg fields:
    :arg highlight:
    :arg inner_hits:
    :arg matched_queries:
    :arg nested:
    :arg ignored:
    :arg ignored_field_values:
    :arg shard:
    :arg node:
    :arg routing:
    :arg slice: The slice the document belongs to, for a slice-enabled
        index (`index.slice.enabled` set to `true`).
    :arg source:
    :arg rank:
    :arg seq_no:
    :arg primary_term:
    :arg version:
    :arg sort:
    """

    index: str
    id: str
    score: Union[float, None]
    explanation: "Explanation"
    fields: Mapping[str, Any]
    highlight: Mapping[str, Sequence[str]]
    inner_hits: Mapping[str, "InnerHitsResult"]
    matched_queries: Union[Sequence[str], Mapping[str, float]]
    nested: "NestedIdentity"
    ignored: Sequence[str]
    ignored_field_values: Mapping[str, Sequence[Any]]
    shard: str
    node: str
    routing: str
    slice: str
    source: Any
    rank: int
    seq_no: int
    primary_term: int
    version: int
    sort: Sequence[Union[int, float, str, bool, None]]


class HitsMetadata(AttrDict[Any]):
    """
    :arg hits: (required)
    :arg total: Total hit count information, present only if
        `track_total_hits` wasn't `false` in the search request.
    :arg max_score:
    """

    hits: Sequence["Hit"]
    total: Union["TotalHits", int]
    max_score: Union[float, None]


class Indeterminable(AttrDict[Any]):
    """
    :arg reason: (required)
    """

    reason: str


class InferenceAggregate(AttrDict[Any]):
    """
    :arg value:
    :arg feature_importance:
    :arg top_classes:
    :arg warning:
    :arg meta:
    """

    value: Union[int, float, str, bool, None]
    feature_importance: Sequence["InferenceFeatureImportance"]
    top_classes: Sequence["InferenceTopClassEntry"]
    warning: str
    meta: Mapping[str, Any]


class InferenceClassImportance(AttrDict[Any]):
    """
    :arg class_name: (required)
    :arg importance: (required)
    """

    class_name: str
    importance: float


class InferenceFeatureImportance(AttrDict[Any]):
    """
    :arg feature_name: (required)
    :arg importance:
    :arg classes:
    """

    feature_name: str
    importance: float
    classes: Sequence["InferenceClassImportance"]


class InferenceTopClassEntry(AttrDict[Any]):
    """
    :arg class_name: (required)
    :arg class_probability: (required)
    :arg class_score: (required)
    """

    class_name: Union[int, float, str, bool, None]
    class_probability: float
    class_score: float


class InnerHitsResult(AttrDict[Any]):
    """
    :arg hits: (required)
    """

    hits: "HitsMetadata"


class IpPrefixAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["IpPrefixBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "IpPrefixBucket"]:
        return self.buckets  # type: ignore[return-value]


class IpPrefixBucket(AttrDict[Any]):
    """
    :arg is_ipv6: (required)
    :arg key: (required)
    :arg prefix_length: (required)
    :arg doc_count: (required)
    :arg netmask:
    """

    is_ipv6: bool
    key: str
    prefix_length: int
    doc_count: int
    netmask: str


class IpRangeAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["IpRangeBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "IpRangeBucket"]:
        return self.buckets  # type: ignore[return-value]


class IpRangeBucket(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg key:
    :arg from:
    :arg to:
    """

    doc_count: int
    key: str
    from_: str
    to: str


class KnnCollectorResult(AttrDict[Any]):
    """
    :arg name: (required)
    :arg reason: (required)
    :arg time_in_nanos: (required)
    :arg time:
    :arg children:
    """

    name: str
    reason: str
    time_in_nanos: Any
    time: Any
    children: Sequence["KnnCollectorResult"]


class KnnQueryProfileBreakdown(AttrDict[Any]):
    """
    :arg advance: (required)
    :arg advance_count: (required)
    :arg build_scorer: (required)
    :arg build_scorer_count: (required)
    :arg compute_max_score: (required)
    :arg compute_max_score_count: (required)
    :arg count_weight: (required)
    :arg count_weight_count: (required)
    :arg create_weight: (required)
    :arg create_weight_count: (required)
    :arg into_bit_set: (required)
    :arg into_bit_set_count: (required)
    :arg match: (required)
    :arg match_count: (required)
    :arg next_doc: (required)
    :arg next_doc_count: (required)
    :arg score: (required)
    :arg score_count: (required)
    :arg set_min_competitive_score: (required)
    :arg set_min_competitive_score_count: (required)
    :arg shallow_advance: (required)
    :arg shallow_advance_count: (required)
    """

    advance: int
    advance_count: int
    build_scorer: int
    build_scorer_count: int
    compute_max_score: int
    compute_max_score_count: int
    count_weight: int
    count_weight_count: int
    create_weight: int
    create_weight_count: int
    into_bit_set: int
    into_bit_set_count: int
    match: int
    match_count: int
    next_doc: int
    next_doc_count: int
    score: int
    score_count: int
    set_min_competitive_score: int
    set_min_competitive_score_count: int
    shallow_advance: int
    shallow_advance_count: int


class KnnQueryProfileResult(AttrDict[Any]):
    """
    :arg type: (required)
    :arg description: (required)
    :arg time_in_nanos: (required)
    :arg breakdown: (required)
    :arg time:
    :arg debug:
    :arg children:
    """

    type: str
    description: str
    time_in_nanos: Any
    breakdown: "KnnQueryProfileBreakdown"
    time: Any
    debug: Mapping[str, Any]
    children: Sequence["KnnQueryProfileResult"]


class LearningToRankRescoreProfile(AttrDict[Any]):
    """
    :arg type: (required)
    :arg breakdown: (required)
    :arg description: (required) What the rescorer runs.
    :arg time_in_nanos: (required) The total time spent in the rescorer,
        including the time spent running its queries.
    :arg time: The time spent in the rescorer, in human-readable units.
        Only returned when `human` is `true`.
    :arg debug: Extra details about the rescorer.  Every rescorer reports
        `window_size`, the number of top documents it was configured to
        rescore. `timed_out` is set to `true` if the search timed out
        while the rescorer was running. Rescorers can add their own keys.
    """

    type: Any
    breakdown: "LearningToRankRescoreProfileBreakdown"
    description: str
    time_in_nanos: Any
    time: Any
    debug: Mapping[str, Any]


class LearningToRankRescoreProfileBreakdown(AttrDict[Any]):
    """
    :arg build_feature_extractors: (required) The time spent turning the
        feature queries of the model into queries that can score
        documents.
    :arg build_feature_extractors_count: (required)
    :arg feature_extraction: (required) The time spent extracting the
        features of the top documents.
    :arg feature_extraction_count: (required)
    :arg inference: (required) The time spent running the model on the
        extracted features.
    :arg inference_count: (required)
    """

    build_feature_extractors: int
    build_feature_extractors_count: int
    feature_extraction: int
    feature_extraction_count: int
    inference: int
    inference_count: int


class LongRareTermsAggregate(AttrDict[Any]):
    """
    Result of the `rare_terms` aggregation when the field is some kind of
    whole number like a integer, long, or a date.

    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["LongRareTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "LongRareTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class LongRareTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    """

    key: int
    doc_count: int
    key_as_string: str


class LongTermsAggregate(AttrDict[Any]):
    """
    Result of a `terms` aggregation when the field is some kind of whole
    number like a integer, long, or a date.

    :arg doc_count_error_upper_bound:
    :arg sum_other_doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    doc_count_error_upper_bound: int
    sum_other_doc_count: int
    buckets: Sequence["LongTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "LongTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class LongTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    :arg doc_count_error_upper_bound:
    """

    key: int
    doc_count: int
    key_as_string: str
    doc_count_error_upper_bound: int


class MatrixStatsAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg fields:
    :arg meta:
    """

    doc_count: int
    fields: Sequence["MatrixStatsFields"]
    meta: Mapping[str, Any]


class MatrixStatsFields(AttrDict[Any]):
    """
    :arg name: (required)
    :arg count: (required)
    :arg mean: (required)
    :arg variance: (required)
    :arg skewness: (required)
    :arg kurtosis: (required)
    :arg covariance: (required)
    :arg correlation: (required)
    """

    name: str
    count: int
    mean: float
    variance: float
    skewness: float
    kurtosis: float
    covariance: Mapping[str, float]
    correlation: Mapping[str, float]


class MaxAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class MedianAbsoluteDeviationAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class MinAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class MissingAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class MultiTermsAggregate(AttrDict[Any]):
    """
    :arg doc_count_error_upper_bound:
    :arg sum_other_doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    doc_count_error_upper_bound: int
    sum_other_doc_count: int
    buckets: Sequence["MultiTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "MultiTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class MultiTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    :arg doc_count_error_upper_bound:
    """

    key: Sequence[Union[int, float, str, bool, None]]
    doc_count: int
    key_as_string: str
    doc_count_error_upper_bound: int


class NestedAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class NestedIdentity(AttrDict[Any]):
    """
    :arg field: (required)
    :arg offset: (required)
    :arg _nested:
    """

    field: str
    offset: int
    _nested: "NestedIdentity"


class NonStationary(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg r_value: (required)
    :arg trend: (required)
    """

    p_value: float
    r_value: float
    trend: str


class PaginatedSearchFailure(AttrDict[Any]):
    """
    A search failure of a delete by query, reindex or update by query
    request.  The `index`, `node` and `shard` properties are absent when
    the failure has no shard information.

    :arg reason: (required)
    :arg status: (required) The HTTP status code of the failure.
    :arg index:
    :arg node:
    :arg shard:
    """

    reason: "ErrorCause"
    status: int
    index: str
    node: str
    shard: int


class ParentAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class PercentilesBucketAggregate(AttrDict[Any]):
    """
    :arg values: (required)
    :arg meta:
    """

    values: Union[
        Mapping[str, Union[str, float, None]], Sequence["ArrayPercentilesItem"]
    ]
    meta: Mapping[str, Any]


class PhraseSuggest(AttrDict[Any]):
    """
    :arg options: (required)
    :arg length: (required)
    :arg offset: (required)
    :arg text: (required)
    """

    options: Sequence["PhraseSuggestOption"]
    length: int
    offset: int
    text: str


class PhraseSuggestOption(AttrDict[Any]):
    """
    :arg text: (required)
    :arg score: (required)
    :arg highlighted:
    :arg collate_match:
    """

    text: str
    score: float
    highlighted: str
    collate_match: bool


class Profile(AttrDict[Any]):
    """
    :arg shards: (required)
    :arg request: When profiling is enabled, the original query source and
        target indices from the coordinating request.
    """

    shards: Sequence["ShardProfile"]
    request: "SearchRequestCoordinatorMetadata"


class QueryBreakdown(AttrDict[Any]):
    """
    :arg advance: (required)
    :arg advance_count: (required)
    :arg build_scorer: (required)
    :arg build_scorer_count: (required)
    :arg create_weight: (required)
    :arg create_weight_count: (required)
    :arg into_bit_set: (required)
    :arg into_bit_set_count: (required)
    :arg match: (required)
    :arg match_count: (required)
    :arg shallow_advance: (required)
    :arg shallow_advance_count: (required)
    :arg next_doc: (required)
    :arg next_doc_count: (required)
    :arg score: (required)
    :arg score_count: (required)
    :arg compute_max_score: (required)
    :arg compute_max_score_count: (required)
    :arg count_weight: (required)
    :arg count_weight_count: (required)
    :arg set_min_competitive_score: (required)
    :arg set_min_competitive_score_count: (required)
    """

    advance: int
    advance_count: int
    build_scorer: int
    build_scorer_count: int
    create_weight: int
    create_weight_count: int
    into_bit_set: int
    into_bit_set_count: int
    match: int
    match_count: int
    shallow_advance: int
    shallow_advance_count: int
    next_doc: int
    next_doc_count: int
    score: int
    score_count: int
    compute_max_score: int
    compute_max_score_count: int
    count_weight: int
    count_weight_count: int
    set_min_competitive_score: int
    set_min_competitive_score_count: int


class QueryProfile(AttrDict[Any]):
    """
    :arg breakdown: (required)
    :arg description: (required)
    :arg time_in_nanos: (required)
    :arg type: (required)
    :arg debug: Extra details about the query.  Queries run by a rescorer
        include a `rescorer` key with the position of that rescorer in the
        shard's `rescore` array.
    :arg children:
    """

    breakdown: "QueryBreakdown"
    description: str
    time_in_nanos: Any
    type: str
    debug: Mapping[str, Any]
    children: Sequence["QueryProfile"]


class QueryRescoreProfile(AttrDict[Any]):
    """
    :arg type: (required)
    :arg breakdown: (required) The `query` rescorer does not report any
        steps.
    :arg description: (required) What the rescorer runs.
    :arg time_in_nanos: (required) The total time spent in the rescorer,
        including the time spent running its queries.
    :arg time: The time spent in the rescorer, in human-readable units.
        Only returned when `human` is `true`.
    :arg debug: Extra details about the rescorer.  Every rescorer reports
        `window_size`, the number of top documents it was configured to
        rescore. `timed_out` is set to `true` if the search timed out
        while the rescorer was running. Rescorers can add their own keys.
    """

    type: Any
    breakdown: "EmptyObject"
    description: str
    time_in_nanos: Any
    time: Any
    debug: Mapping[str, Any]


class RangeAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["RangeBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "RangeBucket"]:
        return self.buckets  # type: ignore[return-value]


class RangeBucket(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg from:
    :arg to:
    :arg from_as_string:
    :arg to_as_string:
    :arg key: The bucket key. Present if the aggregation is _not_ keyed
    """

    doc_count: int
    from_: float
    to: float
    from_as_string: str
    to_as_string: str
    key: str


class RateAggregate(AttrDict[Any]):
    """
    :arg value: (required)
    :arg value_as_string:
    :arg meta:
    """

    value: float
    value_as_string: str
    meta: Mapping[str, Any]


class ReindexStatus(AttrDict[Any]):
    """
    :arg batches: (required) The number of scroll responses pulled back by
        the reindex.
    :arg deleted: (required) The number of documents that were
        successfully deleted.
    :arg noops: (required) The number of documents that were ignored
        because the script used for the reindex returned a `noop` value
        for `ctx.op`.
    :arg requests_per_second: (required) The number of requests per second
        effectively executed during the reindex.
    :arg retries: (required) The number of retries attempted by reindex.
        `bulk` is the number of bulk actions retried and `search` is the
        number of search actions retried.
    :arg throttled_millis: (required) Number of milliseconds the request
        slept to conform to `requests_per_second`.
    :arg throttled_until_millis: (required) This field should always be
        equal to zero in a `_reindex` response. It only has meaning when
        using the Task API, where it indicates the next time (in
        milliseconds since epoch) a throttled request will be executed
        again in order to conform to `requests_per_second`.
    :arg total: (required) The number of documents that were successfully
        processed.
    :arg version_conflicts: (required) The number of version conflicts
        that reindex hits.
    :arg slice_id: The slice ID
    :arg created: The number of documents that were successfully created.
    :arg throttled:
    :arg throttled_until:
    :arg updated: The number of documents that were successfully updated,
        for example, a document with same ID already existed prior to
        reindex updating it.
    :arg cancelled: The reason for cancellation if the slice was canceled
    """

    batches: int
    deleted: int
    noops: int
    requests_per_second: float
    retries: "Retries"
    throttled_millis: Any
    throttled_until_millis: Any
    total: int
    version_conflicts: int
    slice_id: int
    created: int
    throttled: Any
    throttled_until: Any
    updated: int
    cancelled: str


class Retries(AttrDict[Any]):
    """
    :arg bulk: (required) The number of bulk actions retried.
    :arg search: (required) The number of search actions retried.
    """

    bulk: int
    search: int


class ReverseNestedAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class RoaringBitmapAggregate(AttrDict[Any]):
    """
    Result of the `roaring_bitmap` aggregation.

    :arg value: (required) The distinct values of the field, as a
        base64-encoded portable roaring bitmap. It is `null` if the field
        is unmapped.
    :arg meta:
    """

    value: Union[str, None]
    meta: Mapping[str, Any]


class SamplerAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class ScriptRescoreProfile(AttrDict[Any]):
    """
    :arg type: (required)
    :arg breakdown: (required) The `script` rescorer does not report any
        steps.
    :arg description: (required) What the rescorer runs.
    :arg time_in_nanos: (required) The total time spent in the rescorer,
        including the time spent running its queries.
    :arg time: The time spent in the rescorer, in human-readable units.
        Only returned when `human` is `true`.
    :arg debug: Extra details about the rescorer.  Every rescorer reports
        `window_size`, the number of top documents it was configured to
        rescore. `timed_out` is set to `true` if the search timed out
        while the rescorer was running. Rescorers can add their own keys.
    """

    type: Any
    breakdown: "EmptyObject"
    description: str
    time_in_nanos: Any
    time: Any
    debug: Mapping[str, Any]


class ScriptedMetricAggregate(AttrDict[Any]):
    """
    :arg value: (required)
    :arg meta:
    """

    value: Any
    meta: Mapping[str, Any]


class SearchProfile(AttrDict[Any]):
    """
    :arg collector: (required)
    :arg query: (required)
    :arg rewrite_time: (required)
    """

    collector: Sequence["Collector"]
    query: Sequence["QueryProfile"]
    rewrite_time: int


class SearchRequestCoordinatorMetadata(AttrDict[Any]):
    """
    Coordinator snapshot of the original search request, serialized under
    `profile.request` when profiling is enabled. Introduced in
    Elasticsearch 9.5; omitted when the cluster contains mixed-version
    nodes that do not serialize this metadata.

    :arg source: Original query source from the search request
        (`SearchSourceBuilder` as JSON).
    :arg indices: Target index expressions from the request (before index
        resolution).
    """

    source: Dict[str, Any]
    indices: Sequence[str]


class ShardFailure(AttrDict[Any]):
    """
    :arg reason: (required)
    :arg index:
    :arg node:
    :arg shard:
    :arg status:
    :arg primary:
    """

    reason: "ErrorCause"
    index: str
    node: str
    shard: int
    status: str
    primary: bool


class ShardProfile(AttrDict[Any]):
    """
    :arg aggregations: (required)
    :arg cluster: (required)
    :arg id: (required)
    :arg index: (required)
    :arg node_id: (required)
    :arg searches: (required)
    :arg shard_id: (required)
    :arg dfs:
    :arg fetch:
    :arg rescore: One entry per rescorer, in the order they ran. Omitted
        when the request has no rescorer.
    """

    aggregations: Sequence["AggregationProfile"]
    cluster: str
    id: str
    index: str
    node_id: str
    searches: Sequence["SearchProfile"]
    shard_id: int
    dfs: "DfsProfile"
    fetch: "FetchProfile"
    rescore: Sequence[
        Union[
            "QueryRescoreProfile",
            "ScriptRescoreProfile",
            "LearningToRankRescoreProfile",
        ]
    ]


class ShardStatistics(AttrDict[Any]):
    """
    :arg failed: (required) The number of shards the operation or search
        attempted to run on but failed.
    :arg successful: (required) The number of shards the operation or
        search succeeded on.
    :arg total: (required) The number of shards the operation or search
        will run on overall.
    :arg failures:
    :arg skipped:
    """

    failed: int
    successful: int
    total: int
    failures: Sequence["ShardFailure"]
    skipped: int


class SignificantLongTermsAggregate(AttrDict[Any]):
    """
    :arg bg_count:
    :arg doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    bg_count: int
    doc_count: int
    buckets: Sequence["SignificantLongTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "SignificantLongTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class SignificantLongTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg score: (required)
    :arg bg_count: (required)
    :arg doc_count: (required)
    :arg key_as_string:
    """

    key: int
    score: float
    bg_count: int
    doc_count: int
    key_as_string: str


class SignificantStringTermsAggregate(AttrDict[Any]):
    """
    :arg bg_count:
    :arg doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    bg_count: int
    doc_count: int
    buckets: Sequence["SignificantStringTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "SignificantStringTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class SignificantStringTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg score: (required)
    :arg bg_count: (required)
    :arg doc_count: (required)
    """

    key: str
    score: float
    bg_count: int
    doc_count: int


class SimpleValueAggregate(AttrDict[Any]):
    """
    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class Spike(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg change_point: (required)
    """

    p_value: float
    change_point: int


class StandardDeviationBounds(AttrDict[Any]):
    """
    :arg upper: (required)
    :arg lower: (required)
    :arg upper_population: (required)
    :arg lower_population: (required)
    :arg upper_sampling: (required)
    :arg lower_sampling: (required)
    """

    upper: Union[float, None]
    lower: Union[float, None]
    upper_population: Union[float, None]
    lower_population: Union[float, None]
    upper_sampling: Union[float, None]
    lower_sampling: Union[float, None]


class StandardDeviationBoundsAsString(AttrDict[Any]):
    """
    :arg upper: (required)
    :arg lower: (required)
    :arg upper_population: (required)
    :arg lower_population: (required)
    :arg upper_sampling: (required)
    :arg lower_sampling: (required)
    """

    upper: str
    lower: str
    upper_population: str
    lower_population: str
    upper_sampling: str
    lower_sampling: str


class Stationary(AttrDict[Any]):
    pass


class StatsAggregate(AttrDict[Any]):
    """
    Statistics aggregation result. `min`, `max` and `avg` are missing if
    there were no values to process (`count` is zero).

    :arg count: (required)
    :arg min: (required)
    :arg max: (required)
    :arg avg: (required)
    :arg sum: (required)
    :arg min_as_string:
    :arg max_as_string:
    :arg avg_as_string:
    :arg sum_as_string:
    :arg meta:
    """

    count: int
    min: Union[float, None]
    max: Union[float, None]
    avg: Union[float, None]
    sum: float
    min_as_string: str
    max_as_string: str
    avg_as_string: str
    sum_as_string: str
    meta: Mapping[str, Any]


class StatsBucketAggregate(AttrDict[Any]):
    """
    :arg count: (required)
    :arg min: (required)
    :arg max: (required)
    :arg avg: (required)
    :arg sum: (required)
    :arg min_as_string:
    :arg max_as_string:
    :arg avg_as_string:
    :arg sum_as_string:
    :arg meta:
    """

    count: int
    min: Union[float, None]
    max: Union[float, None]
    avg: Union[float, None]
    sum: float
    min_as_string: str
    max_as_string: str
    avg_as_string: str
    sum_as_string: str
    meta: Mapping[str, Any]


class StepChange(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg change_point: (required)
    """

    p_value: float
    change_point: int


class StringRareTermsAggregate(AttrDict[Any]):
    """
    Result of the `rare_terms` aggregation when the field is a string.

    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["StringRareTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "StringRareTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class StringRareTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: str
    doc_count: int


class StringStatsAggregate(AttrDict[Any]):
    """
    :arg count: (required)
    :arg min_length: (required)
    :arg max_length: (required)
    :arg avg_length: (required)
    :arg entropy: (required)
    :arg distribution:
    :arg min_length_as_string:
    :arg max_length_as_string:
    :arg avg_length_as_string:
    :arg meta:
    """

    count: int
    min_length: Union[int, None]
    max_length: Union[int, None]
    avg_length: Union[float, None]
    entropy: Union[float, None]
    distribution: Union[Mapping[str, float], None]
    min_length_as_string: str
    max_length_as_string: str
    avg_length_as_string: str
    meta: Mapping[str, Any]


class StringTermsAggregate(AttrDict[Any]):
    """
    Result of a `terms` aggregation when the field is a string.

    :arg doc_count_error_upper_bound:
    :arg sum_other_doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    doc_count_error_upper_bound: int
    sum_other_doc_count: int
    buckets: Sequence["StringTermsBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "StringTermsBucket"]:
        return self.buckets  # type: ignore[return-value]


class StringTermsBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    :arg doc_count_error_upper_bound:
    """

    key: Union[int, float, str, bool, None]
    doc_count: int
    doc_count_error_upper_bound: int


class SumAggregate(AttrDict[Any]):
    """
    Sum aggregation result. `value` is always present and is zero if there
    were no values to process.

    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class TDigestPercentileRanksAggregate(AttrDict[Any]):
    """
    :arg values: (required)
    :arg meta:
    """

    values: Union[
        Mapping[str, Union[str, float, None]], Sequence["ArrayPercentilesItem"]
    ]
    meta: Mapping[str, Any]


class TDigestPercentilesAggregate(AttrDict[Any]):
    """
    :arg values: (required)
    :arg meta:
    """

    values: Union[
        Mapping[str, Union[str, float, None]], Sequence["ArrayPercentilesItem"]
    ]
    meta: Mapping[str, Any]


class TTestAggregate(AttrDict[Any]):
    """
    :arg value: (required)
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class TermSuggest(AttrDict[Any]):
    """
    :arg options: (required)
    :arg length: (required)
    :arg offset: (required)
    :arg text: (required)
    """

    options: Sequence["TermSuggestOption"]
    length: int
    offset: int
    text: str


class TermSuggestOption(AttrDict[Any]):
    """
    :arg text: (required)
    :arg score: (required)
    :arg freq: (required)
    :arg highlighted:
    :arg collate_match:
    """

    text: str
    score: float
    freq: int
    highlighted: str
    collate_match: bool


class TimeSeriesAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["TimeSeriesBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "TimeSeriesBucket"]:
        return self.buckets  # type: ignore[return-value]


class TimeSeriesBucket(AttrDict[Any]):
    """
    :arg key: (required)
    :arg doc_count: (required)
    """

    key: Mapping[str, Union[int, float, str, bool, None]]
    doc_count: int


class TopHitsAggregate(AttrDict[Any]):
    """
    :arg hits: (required)
    :arg meta:
    """

    hits: "HitsMetadata"
    meta: Mapping[str, Any]


class TopMetrics(AttrDict[Any]):
    """
    :arg sort: (required)
    :arg metrics: (required)
    """

    sort: Sequence[Union[Union[int, float, str, bool, None], None]]
    metrics: Mapping[str, Union[Union[int, float, str, bool, None], None]]


class TopMetricsAggregate(AttrDict[Any]):
    """
    :arg top: (required)
    :arg meta:
    """

    top: Sequence["TopMetrics"]
    meta: Mapping[str, Any]


class TotalHits(AttrDict[Any]):
    """
    :arg relation: (required)
    :arg value: (required)
    """

    relation: Literal["eq", "gte"]
    value: int


class TrendChange(AttrDict[Any]):
    """
    :arg p_value: (required)
    :arg r_value: (required)
    :arg change_point: (required)
    """

    p_value: float
    r_value: float
    change_point: int


class UnmappedRareTermsAggregate(AttrDict[Any]):
    """
    Result of a `rare_terms` aggregation when the field is unmapped.
    `buckets` is always empty.

    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence[Any]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, Any]:
        return self.buckets  # type: ignore[return-value]


class UnmappedSamplerAggregate(AttrDict[Any]):
    """
    :arg doc_count: (required)
    :arg meta:
    """

    doc_count: int
    meta: Mapping[str, Any]


class UnmappedSignificantTermsAggregate(AttrDict[Any]):
    """
    Result of the `significant_terms` aggregation on an unmapped field.
    `buckets` is always empty.

    :arg bg_count:
    :arg doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    bg_count: int
    doc_count: int
    buckets: Sequence[Any]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, Any]:
        return self.buckets  # type: ignore[return-value]


class UnmappedTermsAggregate(AttrDict[Any]):
    """
    Result of a `terms` aggregation when the field is unmapped. `buckets`
    is always empty.

    :arg doc_count_error_upper_bound:
    :arg sum_other_doc_count:
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    doc_count_error_upper_bound: int
    sum_other_doc_count: int
    buckets: Sequence[Any]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, Any]:
        return self.buckets  # type: ignore[return-value]


class ValueCountAggregate(AttrDict[Any]):
    """
    Value count aggregation result. `value` is always present.

    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]


class VariableWidthHistogramAggregate(AttrDict[Any]):
    """
    :arg buckets: (required) the aggregation buckets as a list
    :arg meta:
    """

    buckets: Sequence["VariableWidthHistogramBucket"]
    meta: Mapping[str, Any]

    @property
    def buckets_as_dict(self) -> Mapping[str, "VariableWidthHistogramBucket"]:
        return self.buckets  # type: ignore[return-value]


class VariableWidthHistogramBucket(AttrDict[Any]):
    """
    :arg min: (required)
    :arg key: (required)
    :arg max: (required)
    :arg doc_count: (required)
    :arg min_as_string:
    :arg key_as_string:
    :arg max_as_string:
    """

    min: float
    key: float
    max: float
    doc_count: int
    min_as_string: str
    key_as_string: str
    max_as_string: str


class WeightedAvgAggregate(AttrDict[Any]):
    """
    Weighted average aggregation result. `value` is missing if the weight
    was set to zero.

    :arg value: (required) The metric value. A missing value generally
        means that there was no data to aggregate, unless specified
        otherwise.
    :arg value_as_string:
    :arg meta:
    """

    value: Union[float, None]
    value_as_string: str
    meta: Mapping[str, Any]
