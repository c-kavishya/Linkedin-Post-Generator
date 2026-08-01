import pandas as pd
import json


class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        self.df = None
        self.unique_tags = None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as f:
            posts = json.load(f)
            self.df = pd.json_normalize(posts)

            # Categorize post length
            self.df['length'] = self.df['line_count'].apply(self.categorize_length)

            # Extract unique tags cleanly across all posts
            all_tags = [tag for tags_list in self.df['tags'] for tag in tags_list]
            self.unique_tags = list(set(all_tags))

    def get_filtered_posts(self, length, language, tag, tone):

        df_filtered = self.df[
            (self.df['tags'].apply(lambda tags: tag in tags)) &
            (self.df['language'] == language) &
            (self.df['length'] == length) &
            (self.df['writing_tone'] == tone)
            ]
        return df_filtered.to_dict(orient='records')

    def categorize_length(self, line_count):
        if line_count < 5:
            return "Short"
        elif 5 <= line_count <= 10:
            return "Medium"
        else:
            return "Long"

    def get_tags(self):
        return self.unique_tags


if __name__ == '__main__':
    fs = FewShotPosts()
    posts = fs.get_filtered_posts("Short", "Sinhala", "Tech Tips", "Educational")
    print("Filtered Posts Count:", len(posts))
    print(posts)