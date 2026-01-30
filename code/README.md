# Notes on Code

This folder contains the relevant python and juptner notebook files to our final research paper. The files are labeled according to the order they are run, and the files in this directory all focus on our main research question regarding START Involvement time and START Patient condition during the COVID19 Pandemic. The files in the subdirectory [extra_findings](https://github.com/JSapun/SIP_Research/tree/main/code/extra_findings) contain more notebooks and py scripts that extend our research past what was originally discussed in the paper.

## File Descriptions
* [00_cleaning_data.ipynb](https://github.com/JSapun/SIP_Research/blob/main/code/00_cleaning_data.ipynb) 
  * Cleans, merges and exports raw excel sheets to dataframe csv.
  * Input: Raw data (.XLSX)
  * Ouptout: Cleaned data
* [01_table1_data_overview.ipynb](https://github.com/JSapun/SIP_Research/blob/main/code/01_table1_data_overview.ipynb)
  * Serves to save a dataframe image of overview of main START data sets used for research. 
  * Input: Cleaned dataframes (.csv)
  * Output: 1 table (.png)
* [02_general_trends.ipynb](https://github.com/JSapun/SIP_Research/blob/main/code/02_general_trends.ipynb)
  * Walkthrough of general trends noticed during preliminary exploration and motivation.
  * Input: Clenaed dataframes
  * Output: 3 figures (.png), two cleaned/merged dataframes (.csv)
* [03_detecting_off_trend.ipynb](https://github.com/JSapun/SIP_Research/blob/main/code/03_detecting_off_trend.ipynb)
  * Set-up for main regression, cruical steps and findings.
  * Input: Cleaned dataframes
  * Output: 1 filtered dataframe consisting of diagnosis names (.csv)
* [04_regression.ipynb](https://github.com/JSapun/SIP_Research/blob/main/code/04_regression.ipynb) 
  * In-depth exploration of main research question regarding START time and patient condition.
  * Input: Cleaned dataframes, output dataframe from ```03_detecting_off_trend.ipynb```
  * Output: 20 figures (2 are saved as .png in output) and 24 OLS summaries (4 are saved as .tex in output)
* [utils.py](https://github.com/JSapun/SIP_Research/blob/main/code/utils.py) - All user defined functions developed for main research question anlaysis. 
