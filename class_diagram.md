# Class Diagram: AdviChart

AdviChart is a chart advisor library. Given a pandas DataFrame, it profiles the
columns, ranks the best chart types, and can draw the top choice in one call.

```mermaid
classDiagram
    class ColumnInfo {
        +KINDS tuple
        -_name
        -str _kind
        -int _missing
        -int _unique
        +name() str
        +kind() str
        +missing() int
        +unique() int
        +is_numeric() bool
        +#95;#95;repr#95;#95;() str
        +#95;#95;eq#95;#95;(other) bool
        +#95;#95;hash#95;#95;() int
    }

    class DataProfile {
        -DataFrame _df
        -list _columns
        +data() DataFrame
        +columns() list
        +columns_of_kind(kind) list
        +summary() str
        -_describe(series)$ ColumnInfo
        +#95;#95;len#95;#95;() int
        +#95;#95;repr#95;#95;() str
    }

    class Recommendation {
        -str _chart_type
        -list _columns
        -float _score
        -str _reason
        -type _chart_class
        +chart_type() str
        +columns() list
        +score() float
        +reason() str
        +chart_class() type
        +#95;#95;lt#95;#95;(other) bool
        +#95;#95;eq#95;#95;(other) bool
        +#95;#95;hash#95;#95;() int
        +#95;#95;repr#95;#95;() str
    }

    class ChartAdvisor {
        -DataProfile _profile
        -list _chart_classes
        +profile() DataProfile
        +recommend(top_n) list
        +explain() str
        +auto_plot() BaseChart
        +register_chart(chart_class) None
    }

    class BaseChart {
        <<abstract>>
        -DataFrame _data
        -list _columns
        -str _title
        -Figure _figure
        +title() str
        +draw()* None
        +columns_for(profile)$ list
        +score(profile)$ float
        +save(path) None
        +show() None
        -_plot_rows(kinds) DataFrame
        +#95;#95;repr#95;#95;() str
    }

    class BarChart {
        +draw() None
        +columns_for(profile)$ list
        +score(profile)$ float
    }
    class LineChart {
        +draw() None
        +columns_for(profile)$ list
        +score(profile)$ float
    }
    class ScatterChart {
        +draw() None
        +columns_for(profile)$ list
        +score(profile)$ float
    }
    class HistogramChart {
        +draw() None
        +columns_for(profile)$ list
        +score(profile)$ float
    }

    ChartAdvisor *-- DataProfile : owns
    DataProfile *-- "1..*" ColumnInfo : contains
    ChartAdvisor ..> Recommendation : creates
    ChartAdvisor ..> BaseChart : builds
    Recommendation ..> BaseChart : points to
    BaseChart ..> DataProfile : scores using
    BaseChart <|-- BarChart
    BaseChart <|-- LineChart
    BaseChart <|-- ScatterChart
    BaseChart <|-- HistogramChart
```
