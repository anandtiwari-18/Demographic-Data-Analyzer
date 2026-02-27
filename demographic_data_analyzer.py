import pandas as pd


def calculate_demographic_data(print_data=True):
    
    df = pd.read_csv("adult.data.csv")

    #How many people of each race are represented
    r_count = df["race"].value_counts()

    # What is the average age of men?
    average_age_men =(df[df["sex"] == "Male"]["age"].mean())
    
    #people who have a Bachelor's degree?
    percentage_bachelors = ( (df["education"] == "Bachelors").mean() * 100)

    # What percentage of people with advanced education make more than 50K?
    higher_education = df["education"].isin(["Bachelors", "Masters", "Doctorate"])

    higher_education_rich =((df[higher_education]["salary"] == ">50K").mean() * 100)

    # What percentage of people without advanced education make more than 50K?
    lower_education_rich =((df[~higher_education]["salary"] == ">50K").mean() * 100)

    #minimum number of hours a person works per week?
    min_work_hours = df["hours-per-week"].min()

    # Percentage of rich among those who work fewest hours
    num_min_workers = df[df["hours-per-week"] == min_work_hours]    
    #it will compare hours pr week 
    rich_percentage = ((num_min_workers["salary"] == ">50K").mean() * 100)

    # What country has the highest percentage of people that earn >50K?
    country_rich_percentage = (
        df.groupby("native-country")["salary"]
        .apply(lambda x: (x == ">50K").mean() * 100)
    )

    highest_earning_country = country_rich_percentage.idxmax()
    highest_earning_country_percentage = round(
        country_rich_percentage.max(), 1
    )

    # Identify the most popular occupation for those who earn >50K in India.
    top_IN_occupation = (
        df[
            (df["native-country"] == "India")
            & (df["salary"] == ">50K")
        ]["occupation"]
        .value_counts()
        .idxmax()
    )

    if print_data:
        print("Number of each race:\n", r_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Higher education rich:", higher_education_rich)
        print("Lower education rich:", lower_education_rich)
        print("Min work time:", min_work_hours)
        print("Rich percentage:", rich_percentage)
        print("Highest earning country:", highest_earning_country)
        print("Highest earning country percentage:", highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        "race_count": r_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }