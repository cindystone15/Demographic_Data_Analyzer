import pandas as pd

#DATE: 02.10.2025
#Author: Cindy Freestone

#note: im still learning so no judgment please - i also removed most comments because it was stressing me out

def calculate_demographic_data(print_data=True):
    # Read data from file
    column_names = [
        "age", 
        "workclass", 
        "fnlwgt", 
        "education", 
        "education-num", 
        "marital-status", 
        "occupation", 
        "relationship", 
        "race", 
        "sex", 
        "capital-gain", 
        "capital-loss", 
        "hours-per-week", 
        "native-country", 
        "salary"
    ]

    df = pd.read_csv("C:/Users/Marcus/Documents/data analysis/challenge_2/adult.data.csv", header=None, names=column_names, skipinitialspace=True)
    race_count = df['race'].value_counts()
    average_age_men = round(df.loc[df["sex"]=="Male","age"].mean(),1) #avg of men

    percentage_bachelors = round((df["education"]=="Bachelors").mean()*100,1) #ppl with bachrlos

    high_salary = df['salary']==">50K"
    higher_education = df["education"].isin(["Bachelors","Masters","Doctorate"])

    num_higher = higher_education.sum()
    num_higher_rich = ((higher_education)&(high_salary)).sum()

    if num_higher == 0:
        higher_education_rich = 0.0
    else:
            higher_education_rich = round((num_higher_rich /num_higher)*100,1) #failed


    num_lower = (~higher_education).sum()
    num_lower_rich = ((~higher_education)&(high_salary)).sum()
    if num_lower ==0:
         lower_education_rich =0.0
    else:
        lower_education_rich = round((num_lower_rich/num_lower)*100,1)

    
    min_work_hours = int(df['hours-per-week'].min())

    min_workers = df[df['hours-per-week'] == min_work_hours]
    num_min_workers = min_workers.shape[0]
    if num_min_workers == 0:
        rich_percentage = 0.0
    else:
        num_min_workers_rich = min_workers[min_workers['salary'] == ">50K"].shape[0]
        rich_percentage = round((num_min_workers_rich / num_min_workers) * 100, 1)



    total_by_country = df['native-country'].value_counts()
    rich_by_country = df[high_salary]['native-country'].value_counts()

    country_rich_percent = (rich_by_country / total_by_country * 100).fillna(0)

    country_rich_percent = country_rich_percent.round(1)
    highest_earning_country = country_rich_percent.idxmax()
    highest_earning_country_percentage = float(country_rich_percent.max())

    india_rich = df[(df['native-country'] == "India") & high_salary]
    if not india_rich.empty:
        top_IN_occupation = india_rich['occupation'].value_counts().idxmax()
    else:
        top_IN_occupation = None


    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }