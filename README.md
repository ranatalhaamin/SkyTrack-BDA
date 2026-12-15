# SkyTrack: Big Data Analytics on US Flight Delays

Course project for CSL-488 Big Data Analytics Lab (Lab 16), Bahria University Islamabad.
Class: BS (IT)-6 (A), Fall 2026. Submitted to: Hamza Afzal.

Authors:
- Muhammad Talha Amin (01-135241-054)
- Hashir Hayat (01-135241-017)

Live dashboard: https://skytrack.streamlit.app
Dataset folder (Google Drive): https://drive.google.com/drive/folders/1BaDxxtvsUXyxv5Mczbw5m1exPuGGjjkJ?usp=drive_link
Final report: report/final_report.pdf

## What it does
Analyses 5,298,998 US domestic flights (BTS On-Time Performance, January to September 2026) with Apache Spark, a Hadoop Streaming MapReduce job, Pandas and NumPy. The results are served in a nine-page Streamlit dashboard with a delay-risk prediction page.

## Main results
- 23.48% of completed flights arrived 15 or more minutes late; 2.05% of all flights were cancelled.
- Highest airline delay rate: NK Spirit (35.2%). Largest delay cause: late aircraft (40.1% of delay minutes).
- Best model: Random Forest (depth 10), test ROC-AUC 0.689 (time-based split: train Jan-Jun, validate Jul, test Aug-Sep).
- Pandas vs Spark (Spark in local mode, same machine): Pandas was faster at every size; 31.46 s vs 87.47 s on the full data.
- The MapReduce job gives the same airline counts and delay rates as Spark.

## Folder structure
- notebooks/    Colab notebook with the full Spark pipeline
- mapreduce/    job.py (mapper and reducer for Hadoop Streaming)
- data/aggregates/  result tables used by the dashboard
- models/       saved prediction model
- dashboard/    Streamlit app
- design/       dashboard design files
- output/figures/   the 11 charts
- report/       final report (PDF)

## Run the dashboard
1. pip install -r requirements.txt
2. streamlit run dashboard/app.py

The Colab notebook needs requirements-colab.txt and the raw BTS CSV files, which are not stored in this repository because of their size (see the Drive link above).

Data source: US Bureau of Transportation Statistics, https://www.transtats.bts.gov

## Pipeline notes
The MapReduce job was run twice: on local files, and on a single-node HDFS (NameNode + DataNode, replication 1) inside Colab. Both runs match the Spark results for all 13 airlines.

Reproduce the full pipeline: open notebooks/SkyTrack_full_pipeline.ipynb in Google Colab, put the BTS CSVs in SkyTrack/raw on Drive, and run the cells in order. The notebook contains the complete code for every step in the report.
