from datetime import datetime as dt
from pathlib import Path

import click
import yaml

from .etl import etl_pipeline
from .feature_engineering import feature_engineering_pipeline


@click.command(
    help="""
Main entry point for the pipeline execution. 
This entrypoint is where everything comes together.

Run the pipelines with various options.

Examples:

  \b
  # Run the pipeline with default options
  python run.py
               
  \b
  # Run the pipeline without cache
  python run.py --no-cache
  
  \b
  # Run only the ETL pipeline
  python run.py --only-etl

"""
)
@click.option(
    "--run-etl",
    is_flag=True,
    default=False,
    help="Whether to run the ETL pipeline.",
)
@click.option(
    "--run-pdf-etl",
    is_flag=True,
    default=False,
    help="Whether to run the PDF ETL pipeline.",
)
@click.option(
    "--run-feature-engineering",
    is_flag=True,
    default=False,
    help="Whether to run FE pipeline",
)
def main(
    run_etl: bool = False,
    run_feature_engineering: bool = False,
    run_pdf_etl: bool = False,
    etl_config_filename: str = "run_etl.yaml",
) -> None:
    assert run_etl or run_pdf_etl or run_feature_engineering, (
        "Please specify action to run"
    )

    pipeline_args = {}

    root_dir = Path(__file__).resolve().parent.parent

    if run_etl:
        run_args_etl = {}
        pipeline_args["config_path"] = root_dir / "config" / etl_config_filename
        assert pipeline_args["config_path"].exists(), (
            f"Config file not found: {pipeline_args['config_path']}"
        )
        pipeline_args["run_name"] = (
            f"digital_data_etl_run_{dt.now().strftime('%Y_%m_%d_%H_%M_%S')}"
        )
        etl_pipeline.with_options(**pipeline_args)(**run_args_etl)

    if run_pdf_etl:
        pipeline_args["config_path"] = root_dir / "config" / "run_pdf_etl.yaml"
        assert pipeline_args["config_path"].exists(), (
            f"Config file not found: {pipeline_args['config_path']}"
        )
        with open(pipeline_args["config_path"]) as f:
            pdf_config = yaml.safe_load(f)
        pdf_folder_path = Path(pdf_config["pdf_folder_path"])
        assert pdf_folder_path.is_dir(), f"PDF folder not found: {pdf_folder_path}"
        run_args_etl = {
            "links": [str(p.resolve()) for p in pdf_folder_path.glob("*.pdf")]
        }
        pipeline_args["run_name"] = (
            f"pdf_etl_run_{dt.now().strftime('%Y_%m_%d_%H_%M_%S')}"
        )
        etl_pipeline.with_options(**pipeline_args)(**run_args_etl)

    if run_feature_engineering:
        run_args_fe = {}
        #pipeline_args["config_path"] = root_dir / "config" / "feature_engineering.yaml"
        pipeline_args["run_name"] = (
            f"feature_engineering_run_{dt.now().strftime('%Y_%m_%d_%H_%M_%S')}"
        )
        feature_engineering_pipeline.with_options(**pipeline_args)(**run_args_fe)


if __name__ == "__main__":
    main()
