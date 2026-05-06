import pandas as pd
import numpy as np
import os

def generate_ab_test_sample_data(n_per_group=1100, seed=42):
    """
    Simulates e-commerce A/B test data for a recommendation engine.
    """

    # (Seed) ااگر نقطه شروع یکسان باشد، خروجی فرمول تولبد اعداد تصادفی همیشه دقیقاً یکسان خواهد بود
    np.random.seed(42)

    # Define sample size based on our Power Analysis
    n_per_group=1100 
    
    # 1. Generate User IDs
    user_ids = np.arange(1, (n_per_group * 2) + 1)
    
    # 2. Create DataFrame
    df = pd.DataFrame({'user_id': user_ids})
    
    # 3. Assign Groups
    df['group'] = ['control'] * n_per_group + ['treatment'] * n_per_group
    
    # 4. Simulate Device Type (60% Mobile, 40% Desktop)
    df['device'] = np.random.choice(['mobile', 'desktop'], size=len(df), p=[0.6, 0.4])
    
    # 5. Simulate Conversions
    # Control: 20% conversion, Treatment: 25% conversion
    control_conv = np.random.binomial(1, 0.20, n_per_group)
    treatment_conv = np.random.binomial(1, 0.25, n_per_group)
    df['converted'] = np.concatenate([control_conv, treatment_conv])
    
    # 6. Shuffle the data
    df = df.sample(frac=1).reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    # Ensure the data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Generate data
    data = generate_ab_test_sample_data()
    
    # Save to CSV
    data.to_csv('data/ab_test_data.csv', index=False)
    print("Success: Data generated and saved to data/ab_test_data.csv")