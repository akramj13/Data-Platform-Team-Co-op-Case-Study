# ----------------------------------
# Data Cleaning and Transformation Script
# BY Akram Jamil
# ----------------------------------

import pandas as pd
import re
from io import StringIO


def main():
    # The provided data
    data = 'Airline Code;DelayTimes;FlightCodes;To_From\nAir Canada (!);[21, 40];20015.0;WAterLoo_NEWYork\n<Air France> (12);[];;Montreal_TORONTO\n(Porter Airways. );[60, 22, 87];20035.0;CALgary_Ottawa\n12. Air France;[78, 66];;Ottawa_VANcouvER\n""".\\.Lufthansa.\\.""";[12, 33];20055.0;london_MONTreal\n'
    
    # Parse the data into a DataFrame
    df = pd.read_csv(StringIO(data), sep=';')
    
    # For debugging purposes:
    # print("Original Data:")
    # print(df)
    # print("\n" + "="*50 + "\n")
    
    # Apply transformations
    df_transformed = transform_data(df)
    
    print("Transformed Data:")
    print(df_transformed)
    
    # Convert back to string format
    stringified_data = df_transformed.to_csv(sep=';', index=False, lineterminator='\n')
    print("\nStringified Data:")
    print(repr(stringified_data))

    # For debugging purposes:
    # print("\nData Types:")
    # print(df_transformed.dtypes)


def transform_data(df):
    """Apply all required transformations to the DataFrame"""
    df = df.copy()
    
    df = question_1(df)
    df = question_2(df)
    df = question_3(df)

    return df


def question_1(df):
    """
    FlightCodes column: Some values are null. Flight Codes are supposed to increase 
    by 10 with each row so 1010 and 1030 will have 1020 in the middle. Fill in these 
    missing numbers and make the column an integer column (instead of a float column).
    """
    # Find the first non-null value to determine the starting point
    first_valid_idx = df['FlightCodes'].first_valid_index()
    
    if first_valid_idx is not None:
        # Calculate start code based on the first valid value and its position
        first_code = df.loc[first_valid_idx, 'FlightCodes']
        start_code = int(first_code - (first_valid_idx * 10))
    else:
        # Fallback if no valid values exist
        start_code = 1000
    
    # Generate the complete sequence
    df['FlightCodes'] = [start_code + (i * 10) for i in range(len(df))]
    
    return df


def question_2(df):
    """
    To_From column: Should be split into two separate columns for better analysis! Split on 
    '_' to create two new columns respectively. Also, the case of the column is not very readable, 
    convert the column into capital case.
    """
   
    split_data = df['To_From'].str.split('_', expand=True)
 
    df['To'] = split_data[0].str.upper()
    df['From'] = split_data[1].str.upper()
    
    df = df.drop('To_From', axis=1)
    
    return df


def question_3(df):
    """
    Airline Code column: Clean the Airline Codes to have no punctuation except spaces 
    in the middle. E.g. '(Porter Airways. )' should become 'Porter Airways'.
    """
    def clean_airline_name(name):
        """
        Helper function to clean airline names by removing unwanted punctuation
        """
        # Use regex to remove unwanted characters
        cleaned = re.sub(r'[^\w\s]', '', name)
        
        # Remove leading/trailing whitespace and collapse multiple spaces
        cleaned = ' '.join(cleaned.split())
        
        return cleaned

    # Apply the cleaning function to the Airline Code column
    df['Airline Code'] = df['Airline Code'].apply(clean_airline_name)
    
    return df


if __name__ == "__main__":
    main()
