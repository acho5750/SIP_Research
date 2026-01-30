import statsmodels.api as sm
from matplotlib import pyplot as plt


# Results Part I
def plot_score_trends(df,title='Average ABC Scores for Psychiatric Patients',file=None):
    """
    :param df: Usually a subset to a specific group of START Patients (e.g. psychiatric patients with OCD)
    :param title: A specific title for the graph
    :param file: A specific file name to be saved as
    :return: A plot of the average ABC scores depending on the subsetted df
    """

    plt.rc('xtick', labelsize=10)
    df.reset_index().plot(
                        x='quarter',
                        y=['Irritability/Agitation', 'Lethargy/Social Withdrawal', 'Stereotypic Behavior',
                            'Hyperactivity/Noncompliance', 'Inappropriate Speech'],
                        ylabel='Normalized Score Values',
                        xlabel='Quarters',
                        title=title)
    plt.legend(bbox_to_anchor=(1.04, 1), borderaxespad=0);  # move legend
    if file is not None:
        plt.savefig('../output/' + file, dpi=300, bbox_inches="tight");
    return None


# Results Part II Section 1 - Functions to detect diagnoses that don't follow the trend
def extract_possible_diagnosis(clean_data):
    """
    Extract diagnosis that increased in score during COVID

    :param clean_data: 2019~2020 ABC + Diagnostic
    :return: A list of detected diagnoses
    """
    diagnosis = clean_data["Diagnosis"].values.tolist()

    diag_covid = []
    for name in diagnosis:
        big_df = clean_data[clean_data["Diagnosis"] == name]
        big_df = big_df.drop(["Diagnosis"], axis = 1)

        ## spliting by 2019 and 2020
        pre_big_df = big_df[big_df["quarter"].str.contains("2019")]
        post_big_df = big_df[big_df["quarter"].str.contains("2020")]

        pre_big_df_Q = pre_big_df.copy()
        post_big_df_Q = post_big_df.copy()

        pre_big_df = pre_big_df.drop(["quarter"], axis = 1)
        post_big_df = post_big_df.drop(["quarter"], axis = 1)

        pre_count = len(pre_big_df)
        post_count = len(post_big_df)

        ## including to list when overall 2020 conditions worsened
        for x in range(5):
            if ((pre_big_df.iloc[:,x].sum()/pre_count) < (post_big_df.iloc[:,x].sum()/post_count)) and name not in diag_covid:
                diag_covid.append(name)

        ## inclusing to list if there was a sharp worsening from 2019Q3 to 2020Q2
        if (pre_big_df_Q["quarter"].str.contains("2019Q3").any() and pre_big_df_Q["quarter"].str.contains
                ("2019Q4").any() and post_big_df_Q["quarter"].str.contains("2020Q1").any() and post_big_df_Q
            ["quarter"].str.contains("2020Q2").any()):
            pre_big_df_Q = pre_big_df_Q.drop(["quarter"], axis = 1)
            post_big_df_Q = post_big_df_Q.drop(["quarter"], axis = 1)
            ## including to list when there was an increase at the start of COVID
            for x in range(5):
                if (pre_big_df.iloc[-2: ,x].sum() < post_big_df.iloc[0:2 ,x].sum()) and name not in diag_covid:
                    diag_covid.append(name)


    return diag_covid
    
def extract_diagnosis_time(clean_data):
    """
    Detecting diagnoses that had increased START involvment during COVID

    :param clean_data: 2019~2020 Time + Diagnostic Data
    :return: A list of detected diagnoses
    """
    diagnosis = clean_data["Diagnosis"].drop_duplicates().values.tolist()

    diag_covid = []
    for name in diagnosis:
        big_df = clean_data[clean_data["Diagnosis"] == name]
        col_df = big_df[["quarter", "avg minutes"]]

        ## spliting by 2019 and 2020
        pre_col_df = col_df[col_df["quarter"].str.contains("2019")]
        post_col_df = col_df[col_df["quarter"].str.contains("2020")]

        pre_count = len(pre_col_df["avg minutes"])
        post_count = len(post_col_df["avg minutes"])

        ## including diagnosis whose START time involvement increased overall from 2019 to 2020 
        if ((pre_col_df["avg minutes"].sum()/pre_count) < (post_col_df["avg minutes"].sum()/post_count)) and name not in diag_covid:
            if name == "Narcissistic Personality Disorder":
                print(name)
                print(str((pre_col_df["avg minutes"].sum()/pre_count)))
                print(str((post_col_df["avg minutes"].sum()/pre_count)))
            diag_covid.append(name)

        ## inclusing to list if there was a sharp increase in time from 2019Q3 to 2020Q2
        if (pre_col_df["quarter"].str.contains("2019Q3").any() and
                pre_col_df["quarter"].str.contains("2019Q4").any() and
                post_col_df["quarter"].str.contains("2020Q1").any() and
                post_col_df["quarter"].str.contains("2020Q2").any() and
                (pre_col_df["avg minutes"].iloc[-2:].sum() < post_col_df["avg minutes"].iloc[0:2].sum()) and
                name not in diag_covid):
            diag_covid.append(name)

    return diag_covid



# Results Part II Section 2 -
def addMainIssue(input_df):
    """
    Creating Function to Assign a patient condition to each diagnosis
    - if a patient condition increased during covid, add that patient condition
    - if no patient condition increased, add the highest scoring patient condition

    :param input_df: 2019~2020 ABC + Diagnostic + other merge data
    :return: input_df with an additional coloumn 
    """
    diagnosis_list = input_df["Diagnosis"].values.tolist()
    condition_list = ["Irritability/Agitation", "Lethargy/Social Withdrawal", "Stereotypic Behavior",
                      "Hyperactivity/Noncompliance", "Inappropriate Speech"]
    condition_keep = []

    for diagnosis_name in diagnosis_list:

        cond_increase = [] ## this is the list the condition that worsened during COVID-19
        cond_organize = [] ## this is the list of orders patient condition by score (high to low)

        diag_df = input_df[input_df["Diagnosis"] == diagnosis_name]
        diag_df_clean = diag_df[
            ["quarter", "Irritability/Agitation", "Lethargy/Social Withdrawal", "Stereotypic Behavior",
             "Hyperactivity/Noncompliance", "Inappropriate Speech"]]

        ## spliting by 2019 and 2020
        pre_col_df = diag_df_clean[diag_df_clean["quarter"].str.contains("2019")]
        post_col_df = diag_df_clean[diag_df_clean["quarter"].str.contains("2020")]

        for condition_name in condition_list:
            if pre_col_df[condition_name].mean() < post_col_df[condition_name].mean():
                cond_increase.append(condition_name)

        for condition_name in condition_list:
            total_mean = diag_df_clean[condition_name].mean()
            cond_organize.append([condition_name, total_mean])

        ## if none were selected, add the highest score to the list
        if len(cond_increase) < 1:
            ## sorting cond_organize
            for i in range(0, 5):
                pivot = cond_organize[i]
                for j in range(i, 5):
                    if cond_organize[i][1] < cond_organize[j][1]:
                        cond_organize[i] = cond_organize[j]
                        cond_organize[j] = pivot
                        pivot = cond_organize[i]

            cond_increase.append(cond_organize[0][0])

        condition_keep.append(cond_increase)

    input_df["condition_woresen"] = condition_keep

    return input_df

    
def regressionAnalysis(X , y):
    """
    Function that returns regression results
    :param X: X variable(s) for regression
    :param y: y variable for regression
    :return: an OLS datatype
    """
    X = sm.add_constant(X)
    model = sm.OLS(y, X, missing='drop')
    model_result = model.fit()

    return model_result

