import pandas as pd
import datetime
from datetime import date
from dateutil.relativedelta import relativedelta
from matplotlib import pyplot as plt


# Section 1
def change_in_behavior_by_year(df, trait, years, normalize=True):
    """
    This function works in conjunction with traits_choice_by_year & traits_choice_by_year_plot.

    :param df: Dataframe
    :param trait: One specific trait to run calculation on
    :param years: A list of years for function to run calculation on
    :param normalize: Default is set to true, will return a percentage rather than count
    :return: A list of percentage of occurrence in a pd series for each year
    """
    years_list = years.copy()  # copy
    years_list.append('2021')  # include a reference year for last element

    data_list = []
    for i in range(len(years_list) - 1):  # to iterate and calculate data per year
        subset_years = df[(df['Date Enrolled in START'] >= '{}-01-01'.format(years_list[i])) &  # subset to each year
                          (df['Date Enrolled in START'] < '{}-01-01'.format(years_list[i + 1]))]

        often_trait = len([1 for x in subset_years['presenting_problems_cleaned'] if trait in str(x)])  # percentage
        if len(subset_years) == 0:
            data_list.append(0)
        elif normalize:
            percent_often = round(often_trait / len(subset_years), 2)
            data_list.append(percent_often)
        else:
            data_list.append(often_trait)

    return data_list
def traits_choice_by_year(df, traits, years, normalize=True):
    """
    This function return a dataframe consisting of requested traits, and the reported
    percentage for each trait for the years range.

    :param df: Dataframe
    :param traits: A list of traits to iterate through
    :param years: A list of years
    :param normalize: Default is set to true, passed on to change_in_behavior_by_year
    :return: A dataframe with requested traits and percentage for the requested years
    """
    new_traits_df = pd.DataFrame(index=years)  # set index
    for trait in traits:
        new_col = change_in_behavior_by_year(df, trait, years, normalize)  # run first function to get series of data
        new_traits_df[trait] = new_col
    return new_traits_df
def traits_choice_by_year_plot(df, traits, years, file='random_name', normalize=True):
    """
    This function takes in certain parameters and passes it along to traits_choice_by_year and
    change_in_behavior_by_year. Then, this function will plot those values and save the plot as a png.

    :param df: Dataframe
    :param traits: Specific list of traits
    :param years: Specific range of years
    :param file: Specific file name to save png as
    :param normalize: Default is set to true, passed on to traits_choice_by_year
    :return: A plot of behavioral reports of Start Participants on a range of years
    """
    traits_choice_by_year(df, traits, years, normalize).reset_index().rename(
        columns={'index': 'year'}).plot();  # function call
    plt.xticks(range(len(years)), years);  # show x labels
    plt.tick_params(axis='x', labelrotation=45);  # rotate x labels
    plt.legend(bbox_to_anchor=(1.04, 1), borderaxespad=0);  # move legend
    plt.ylim([0, 1]);  # set y-axis
    plt.suptitle('Percentage of Behavioral Reports of Start Participants');
    plt.title('Upon Enrollment for the past 12 years');
    plt.ylabel('Normalized Quantile');
    plt.xlabel('Years');
    plt.savefig('../../output/extra_findings_output/'+file, dpi=300, bbox_inches="tight");
    return None


def change_in_behavior_by_months(df, trait, months):
    """
    This function works in conjunction with traits_choice_by_months & traits_choice_by_months_plot. It calculates
    the normalized count of each trait for each month in the specific range.

    :param df: dataframe
    :param trait: One specific trait to run calculation on
    :param months: A list of specific months
    :return: Data for each behavior trait in a list for select months
    """
    jan_2021_object = datetime.datetime(2021, 1, 1)
    list_of_months = [(jan_2021_object - relativedelta(months=+x)) for x in range(len(months), -1, -1)]

    data_list = []
    for i in range(len(list_of_months) - 1):  # to iterate and calculate data per year

        subset_years = df[(df['Date Enrolled in START'] >= str(list_of_months[i])) &
                          (df['Date Enrolled in START'] < str(list_of_months[i + 1]))]
        often_trait = len([1 for x in subset_years['presenting_problems_cleaned'] if trait in str(x)])
        if len(subset_years) == 0:
            data_list.append(0)
        else:
            percent_often = round(often_trait / len(subset_years), 2)
            data_list.append(percent_often)
    return data_list
def traits_choice_by_months(df, traits, months):
    """
    This function return a dataframe consisting of requested traits, and the reported
    percentage for each trait for the months range during the pandemic.

    :param df: Dataframe
    :param traits: A list of specified traits
    :param months: A list of specified months
    :return: A dataframe with requested traits and percentage for the requested months around COVID19
    """
    new_traits_df = pd.DataFrame(index=months)  # set the index

    for trait in traits:
        new_col = change_in_behavior_by_months(df, trait, months)  # run first function to get list of data per trait
        new_traits_df[trait] = new_col

    return new_traits_df
def traits_choice_by_months_plot(df, traits, months, file='random_name'):
    """
    This function takes in certain parameters and passes it along to traits_choice_by_months and
    change_in_behavior_by_months. Then, this function will plot those values and save the plot as a png.

    :param df: Dataframe
    :param traits: Specific list of traits
    :param months: Specific range of years
    :param file: Specific file name to save png as
    :return: A plot of behavioral reports of Start Participants on a range of months during COVID19
    """
    traits_choice_by_months(df, traits, months).reset_index().rename(
        columns={'index': 'months'}).plot();  # function call
    plt.xticks(range(len(months)), months);  # show x labels
    plt.tick_params(axis='x', labelrotation=60);  # rotate x labels
    plt.legend(bbox_to_anchor=(1.04, 1), borderaxespad=0);  # move legend
    plt.ylim([0, 1]);  # set y-axis
    plt.suptitle('Percentage of Behavioral Reports of Start Participants');
    plt.title('Upon Enrollment during the Covid Pandemic');
    plt.ylabel('Normalized Quantile');
    plt.xlabel('Months');
    plt.savefig('../../output/extra_findings_output/' + file, dpi=300, bbox_inches="tight");
    return None


# Section 2
def family_after_covid(df, column, date='Start', file='random_name'):
    """
    This function aims to look at how covid has affected families and their struggle of being the patient's caregiver.
    It does this by taking in a specific question available in the dataframe, creating indicators for the COVID19
    object, grouping by various columns, and finally plotting the results to a bar graph.

    :param df: feis_data
    :param column: Any column from feis_data that can provide information on disparities after Covid-19
    :param date: Either 'Start' or 'End', however, the difference between the two plots will be negligible
    :param file: file name preference
    :return: Dataframe of value count and plot
    """

    print('Question: ' + column)  # print question for user

    # Set November 2019 object
    covid_object = datetime.datetime(2019, 11, 1, 0, 0)

    # indicators
    if date == 'End':
        df['is_after_Nov_2019'] = df['End Date'] > str(covid_object)
    else:
        df['is_after_Nov_2019'] = df['Start Date'] > str(covid_object)

    print('Number of responses before COVID19: {}'.format(len(df[df['is_after_Nov_2019'] != True])))
    print('Number of responses after COVID19: {}'.format(len(df[df['is_after_Nov_2019'] == True])))

    grouped = df.groupby('is_after_Nov_2019').agg({column: 'value_counts'}).groupby(level=0).transform(
        lambda x: x.div(x.sum())).copy().rename(str.upper, axis='columns').reset_index()

    grouped.columns = ['is_after', 'question', 'count']
    grouped.question = grouped.question.replace(
        {'Difficult to access': 'Difficult', 'Somewhat difficult to access': 'Somewhat difficult',
         'Easy to access': 'Easy', 'Could not access': 'Could not', 'Did not know/answer': 'Unknown',
         'Somewhat easy to access': 'Somewhat easy'})

    # Subset before Nov 2019
    comb_before = grouped[grouped['is_after'] != True]
    # Subset after Nov 2019
    comb_after = grouped[grouped['is_after'] == True]

    # merging of both tables
    plot_comb = pd.merge(comb_before, comb_after, on='question', how='outer', suffixes=('_before', '_after'))

    # # Plot
    plot_comb.plot(x='question',
                   y=['count_before', 'count_after'],
                   kind='bar',
                   rot=0,
                   xlabel='Different Responses', ylabel='Count',
                   title='How Caregivers were Affected Post Covid-19',
                   color=('red', 'blue'),
                   edgecolor='black',
                   stacked=False).legend(["Before Covid", 'After Covid'])
    plt.rc('xtick', labelsize=10)
    plt.tick_params(axis='x', labelrotation=60)
    plt.ylabel('Percentage Count')

    plt.savefig('../../output/extra_findings_output/' + file, dpi=300, bbox_inches="tight")

    return plot_comb


# Section 3
def calculateAge(birth_date):
    """
    This function is simple in nature as it calculates the current age based on the input date of birth.

    :param birth_date: Date of birth of individual
    :return: Current age
    """
    today = date.today()
    age = today.year - birth_date.year - ((birth_date.month, today.day) < (birth_date.month, birth_date.day))
    return age


# Section 4
def plot_score_trends(df,title='Average ABC Scores for Psychiatric Patients',file=None):
    """
    This function can plot the average ABC scores for a dataframe that already contains the ABC scores. Usually, this
    function is run to plot a specific trend for a specific group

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
        plt.savefig('../../output/extra_findings_output/' + file, dpi=300, bbox_inches="tight");
    return None