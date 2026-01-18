import pandas as pd
import random
from itertools import product

# --- 1. Load the dataset ---
def load_data(file_path='dataset.xlsx'):
    """Loads the dataset from an Excel file."""
    try:
        excel_data = pd.ExcelFile(file_path)
        df = excel_data.parse(excel_data.sheet_names[0])
        print("Dataset loaded successfully. Columns:", df.columns.tolist())
        return df
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return None

# --- 2. Rule-Based Filtering ---
def enhanced_rule_based_filtering(df, weather_range, gender, event_name, outfit_type, time):
    """
    Filters dress recommendations based on weather, gender, event name, outfit type, and time.
    """
    if df is None:
        return pd.DataFrame()

    filtered_data = df[
        (df['Weather Range'].str.contains(weather_range, na=False)) &
        (df['Gender'].str.contains(gender, na=False)) &
        (df['Event Name'].str.contains(event_name, na=False)) &
        (df['Time'].str.contains(time, na=False)) &
        (df['OutfitType'].str.contains(outfit_type, na=False))
    ].copy()

    suggestion_columns = [
        'OutfitType', 'Event Name', 'Dress Type', 'Dress Color',
        'Shoes Type', 'Shoes Color', 'Upper layer', 'Upper layer color', 'Dress Fabric/Texture'
    ]
    
    # Ensure all suggestion columns exist, fill with empty strings if not
    for col in suggestion_columns:
        if col not in filtered_data.columns:
            filtered_data[col] = ''

    return filtered_data[suggestion_columns]

# --- 3. Interactive Recommendation Generation with Feedback ---
def recommend_outfits_with_feedback(rule_data, weather, gender, event, outfit, time_of_day):
    """
    Generates outfit recommendations based on filtered rules and asks for user feedback 
    to refine and regenerate if necessary.
    """
    if rule_data.empty:
        print("No matching rules found to generate outfits.")
        return pd.DataFrame()

    # Extract all possible options from the filtered rule data
    pools = {
        'Dress Type': list(set(item for sublist in rule_data['Dress Type'].str.split(',').dropna() for item in sublist if item.strip())),
        'Dress Color': list(set(item for sublist in rule_data['Dress Color'].str.split(',').dropna() for item in sublist if item.strip())),
        'Shoes Type': list(set(item for sublist in rule_data['Shoes Type'].str.split(',').dropna() for item in sublist if item.strip())),
        'Shoes Color': list(set(item for sublist in rule_data['Shoes Color'].str.split(',').dropna() for item in sublist if item.strip())),
        'Upper layer': list(set(item for sublist in rule_data['Upper layer'].str.split(',').dropna() for item in sublist if item.strip())),
        'Upper layer color': list(set(item for sublist in rule_data['Upper layer color'].str.split(',').dropna() for item in sublist if item.strip())),
        'Dress Fabric/Texture': list(set(item for sublist in rule_data['Dress Fabric/Texture'].str.split(',').dropna() for item in sublist if item.strip()))
    }

    # Ensure pools are not empty to avoid errors with random.choice
    for key, value in pools.items():
        if not value:
            pools[key] = ['N/A'] # Use a placeholder if no options are available

    attempt = 1
    while True:
        print(f"\nAttempt {attempt}: Here are 3 outfit recommendations:")
        
        # Generate 3 unique, diverse outfits
        outfits = set()
        while len(outfits) < 3:
            new_outfit = (
                random.choice(pools['Dress Type']),
                random.choice(pools['Dress Color']),
                random.choice(pools['Shoes Type']),
                random.choice(pools['Shoes Color']),
                random.choice(pools['Upper layer']),
                random.choice(pools['Upper layer color']),
                random.choice(pools['Dress Fabric/Texture'])
            )
            outfits.add(new_outfit)
        
        recommendations_df = pd.DataFrame(list(outfits), columns=pools.keys())
        print(recommendations_df)

        # Save and get feedback
        recommendations_df.to_excel('recommended_outfits.xlsx', index=False)
        print("Recommendations saved to 'recommended_outfits.xlsx'")
        
        feedback = input("Do you accept these recommendations? (yes/no): ").lower()
        if feedback == 'yes':
            print("Great! Recommendations accepted.")
            return recommendations_df
        else:
            print("Regenerating all outfit attributes (types & colors)...\n")
            attempt += 1
            if attempt > 5: # Safety break
                print("Could not find suitable recommendations after 5 attempts.")
                break

# --- Main execution block ---
if __name__ == "__main__":
    # 1. Load data
    main_dataset = load_data('dataset.xlsx')

    if main_dataset is not None:
        # 2. Get user input for filtering
        weather_input = "0-10"
        gender_input = "Male"
        event_input = "Aqiqa"
        outfit_input = "Formal"
        time_of_day_input = "Night"

        # 3. Apply rule-based filtering
        rule_based_suggestions = enhanced_rule_based_filtering(
            main_dataset, weather_input, gender_input, event_input, outfit_input, time_of_day_input
        )
        
        # Save the intermediate filtered rules
        rule_based_suggestions.to_excel('rule_based_recommendations.xlsx', index=False)
        print("\nFiltered rules saved to 'rule_based_recommendations.xlsx'")
        print(rule_based_suggestions.head())

        # 4. Generate recommendations with feedback loop
        final_recommendations = recommend_outfits_with_feedback(
            rule_based_suggestions, weather_input, gender_input, event_input, outfit_input, time_of_day_input
        )
        
        print("\n--- Final Accepted Recommendations ---")
        print(final_recommendations)
