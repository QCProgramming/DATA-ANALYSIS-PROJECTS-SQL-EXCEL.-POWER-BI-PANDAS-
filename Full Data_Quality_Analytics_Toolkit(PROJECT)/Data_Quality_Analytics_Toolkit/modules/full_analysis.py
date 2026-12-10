"""
FULL ANALYSIS PIPELINE

Purpose:
Run every analysis module automatically.
"""

from modules.cleanup import (
    cleanup_previous_outputs
)

from modules.datatype_converter import (
    convert_data_types
)

from modules.data_profiler import (
    profile_data
)

from modules.data_dictionary import (
    create_dictionary
)

from modules.data_health import (
    calculate_health_score
)

from modules.data_validator import (
    validate_data
)

from modules.outlier_detector import (
    detect_outliers
)

from modules.data_cleaner import (
    clean_data
)

from modules.correlation_analysis import (
    correlation_report
)

from modules.kpi_engine import (
    generate_kpis
)

from modules.insight_generator import (
    generate_insights
)

from modules.recommendations import (
    generate_recommendations
)

from modules.executive_summary import (
    executive_summary
)

from modules.chart_generator import (
    generate_all_charts
)

from modules.column_report import (
    create_column_report
)

from modules.pdf_report import (
    generate_pdf_report
)

from modules.export_report import (
    export_clean_data
)

from modules.project_logger import (
    project_log
)


def run_full_analysis(df):

    cleanup_previous_outputs()

    print(
        "\nRunning Full Analysis..."
    )

    project_log(
        "Analysis Started"
    )

    df = convert_data_types(df)

    profile_data(df)

    create_dictionary(df)

    calculate_health_score(df)

    validate_data(df)

    detect_outliers(df)

    df = clean_data(df)

    correlation_report(df)

    generate_kpis(df)

    generate_insights(df)

    generate_recommendations(df)

    executive_summary(df)

    generate_all_charts(df)

    create_column_report(df)

    generate_pdf_report(df)

    export_clean_data(df)

    project_log(
        "Analysis Complete"
    )

    return df