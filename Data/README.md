# Notes on SIRS data

This folder contains raw and cleaned data. The raw data contains three files,  two of which are limited to the cohort of START participants from January 1, 2019&ndash;December 31, 2020. It's important to note that the third file contains 12 sheets of data. The cleaned data consists of limited cleaned data that allows for quick access without reloading of the full SIRS data set.
 
`Client Local Id` uniquely identifies each participant across these data sets.

To ensure anonymity for START participants and prevent their re-identification, data on region and county have been removed from all files, and dates of birth and enrollment in START have been converted to `MM/1/YYYY` format&mdash;however, dates in the Time Data file weren't altered to protect their finer time-scale.

# List of raw files

### 1. [**Dartmouth Data Set.xlsx**](https://github.com/jhaber-zz/QSS20_SIP_data/blob/main/SIRS/Dartmouth%20Data%20Set.xlsx): This full SIRS file contains all demographic information, ABC, RSQ, Diagnosis and medication data, emergency service utilization, and START tool completion dates for all START participants, ranging from September 2009&ndash;December 2020. Its fields correspond to [the data dictionary](https://docs.google.com/spreadsheets/d/1HV5kl3IOzWen91LkHBcFZi3so_angRf8/edit?usp=sharing&ouid=106209867651452643666&rtpof=true&sd=true). Exploration of the 12 datasets inside of the "Data Set" file:

Demographics (demographics_df):
* Patient Information / History
* 'Date Enrolled in START' : 09/01/2009 - 12/1/2020

ABC Data (abc_df):
* Intake & Re-evaluation information of patient condition
* quantitative scores
* ex) scores conditions like Irritability, Hyperactivity, Inappropriate speech, etc.

RSQ Data (rsq_df)
* Recent Stressors Questionaire (RSQ):
* data is formatted in regards to "yes" or "no"
* ex) "Illness of a loved one, caretaker, friend or peer", "A new medication was started"

Medication Review Data (medication_df):
* how many types of medication the patient is consuming
* how many medication the patient is consuming

Diagnostic Data (diagnostic_df):
* type of illness/diagnosis the patient has

Presenting Problems (problems_df):
* types of problem shown at enrollment
* ex) Suicidal ideation, suicidal intention, etc.

Emergency Crisis Services (emergency_df):
* information in regards to emergency reach outs
* how the emergency was dealt

Living Situation change (living_df):
* changes in living location of the patient
* date of move is NOT included

ED Use (ed_df):
* Resource Center visits
* reason for visit and length of stay
* date is NOT included

Law Enforcement (law_df):
* reason for law enforcement
* basic information on how the patient was dealt (Maintained in current setting, Transport to jail or other incarceration, etc.)
* length of stay

In-patient admissions (patient_df):
* instituion the patient was sent to (Community mental health in-patient unit, State psychiatric hospital, etc.)
* reason why they were sent to the instituion

START Tool Dates (tool_df):
* START Action Plan information
* dates are not included

### 2. [**Dartmouth FEIS Data.xlsx**](https://github.com/jhaber-zz/QSS20_SIP_data/blob/main/SIRS/Dartmouth%20FEIS%20Data.xlsx): START conducts semi-structured interviews with caregivers of participants using [the Family Experiences with Severe Mental Illness Scale (FEIS)](https://www.hsri.org/publication/Toolkit_on_Evaluating_Family_Experiences_with_Severe_Mental_Illness). The file contains various open-ended responses to questions such as "In the past year, how difficult has it been caring for your family member?". This file covers only the selected cohort (2019-2020).
* Family Impact
* 'Start Date' : 11/07/2014 - 11/18/2021
* 'End Date' : 11/07/2014 - 11/18/2021      --> Note that there is only a couple days difference between all Start Dates and End Dates
* 'Respondent ID #  (SIRS Local ID)'

### 3. [**Dartmouth Time Data.xlsx**](https://github.com/jhaber-zz/QSS20_SIP_data/blob/main/SIRS/Dartmouth%20Time%20Data.xlsx): This file contains all START services that occurred in the selected time period (2019-2020). In addition to date, their main contents are the lengths and types of START services administered.
* Types of Services
* 'Data' : 01/01/2019 - 12/31/2020
* 'Client Local ID'

