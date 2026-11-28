# Class Diagram: AdviChart

AdviChart is a chart advisor library. Given a pandas DataFrame, it profiles the
columns, ranks the best chart types, and can draw the top choice in one call.

```mermaid
classDiagram
    class ColumnInfo {
        -str _name
        -str _kind
        -int _missing
        -int _unique
        +name() str
        +kind() str
        +missing() int
        +unique() int
        +is_numeric() bool
        +__repr__() str
        +__eq__(other) bool
    }

    class DataProfile {
        -DataFrame _df
        -list _columns
        +columns() list
        +columns_of_kind(kind) list
        +summary() str
        +__len__() int
        +__repr__() str
    }

    class Recommendation {
        -str _chart_type
        -list _columns
        -float _score
        -str _reason
        +chart_type() str
        +columns() list
        +score() float
        +reason() str
        +__lt__(other) bool
        +__eq__(other) bool
        +__repr__() str
    }

    class ChartAdvisor {
        -DataProfile _profile
        -list _chart_classes
        +recommend(top_n) list
        +explain() str
        +auto_plot() BaseChart
        +register_chart(chart_class) None
    }

    class BaseChart {
        <<abstract>>
        -DataFrame _data
        -list _columns
        #str _title
        #Figure _figure
        +title() str
        +draw()* None
        +score(profile)$ float
        +save(path) None
        +show() None
        +__repr__() str
    }

    class BarChart {
        +draw() None
        +score(profile)$ float
    }
    class LineChart {
        +draw() None
        +score(profile)$ float
    }
    class ScatterChart {
        +draw() None
        +score(profile)$ float
    }
    class HistogramChart {
        +draw() None
        +score(profile)$ float
    }

    ChartAdvisor *-- DataProfile : owns
    DataProfile *-- "1..*" ColumnInfo : contains
    ChartAdvisor ..> Recommendation : creates
    ChartAdvisor ..> BaseChart : builds
    Recommendation ..> BaseChart : points to
    BaseChart <|-- BarChart
    BaseChart <|-- LineChart
    BaseChart <|-- ScatterChart
    BaseChart <|-- HistogramChart
```
