import pandas as pd

class AnimaeDataLoader:
    def __init__(self, original_csv: str, processed_csv: str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv
    
    def load_and_process(self):
        #read file on_bad_lines skip all depricated waring and dropna will drop all null column it is cleaning the data
        df = pd.read_csv(self.original_csv, encoding='utf-8', on_bad_lines='skip').dropna()
        #This are the required columns for required csv
        required_cols = {'Name' , 'Genres','sypnopsis'}

        missing = required_cols - set(df.columns)

        if (missing):
            raise ValueError("Missing Column in csv file", missing)
        
        df['combined_info'] = (
            "Title: " + df["Name"] + " Overview: " +df["sypnopsis"] + "Genres : " + df["Genres"]
        )

        df[['combined_info']].to_csv(self.processed_csv , index=False,encoding='utf-8')

        return self.processed_csv




